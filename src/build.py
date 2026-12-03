"""Rebuild ../index.html from the template and the translation files.

    python src/build.py

English text lives in src/charter.template.html (elements marked data-i18n).
Translations live in i18n/<lang>.json, one entry per data-i18n key.
The build stops if a translation is missing a key, has an extra key, or has
different inline markup (<strong>, <em>, <span>, <b>) from the English.
Needs: Python 3 and beautifulsoup4.
"""
import collections, json, pathlib, re, sys
from bs4 import BeautifulSoup

SRC = pathlib.Path(__file__).resolve().parent
HOME = SRC.parent
TPL = SRC / "charter.template.html"
I18N = HOME / "i18n"
OUT = HOME / "index.html"
LANGS = ["zh", "es", "fr", "pt", "ru", "ar", "ja", "ko"]
JS_EN = {"js.stop": "STOP", "js.hold": "HOLD", "js.running": "Running", "js.stoppedBar": "Stopped · hold to restart",
         "js.ariaStop": "Stop everything moving on this page", "js.ariaHold": "Stopped. Hold for two seconds to restart",
         "js.announceStop": "Stopped. Everything moving on this page has halted. Hold the button for two seconds to restart.",
         "js.announceRestart": "Restarted after a deliberate hold.", "js.loadFail": "This language could not load. Showing English.",
         "meta.title": "The CUSP42 AI Charter", "js.copied": "Copied"}


def tags(s):
    return collections.Counter(re.findall(r"</?[a-z]+(?: (?:class|href)='[^']*')?>", s))


def main():
    html = TPL.read_text(encoding="utf-8")
    assert html.count("<!--I18N_INLINE-->") == 1, "template must contain one <!--I18N_INLINE--> marker"

    en, problems = {}, []
    for el in BeautifulSoup(html, "html.parser").select("[data-i18n]"):
        k = el["data-i18n"]
        v = re.sub(r'(class|href)="([^"]*)"', r"\1='\2'", "".join(str(c) for c in el.contents).strip())
        if k in en and en[k] != v:
            problems.append(f"en: key {k} has two different texts")
        en[k] = v
    en.update(JS_EN)
    (I18N / "en.json").write_text(json.dumps(en, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    bundle = {}
    for lang in LANGS:
        d = json.loads((I18N / f"{lang}.json").read_text(encoding="utf-8"))
        missing, extra = sorted(set(en) - set(d)), sorted(set(d) - set(en))
        if missing:
            problems.append(f"{lang}: missing {missing}")
        if extra:
            problems.append(f"{lang}: extra {extra}")
        for k in set(en) & set(d):
            if tags(en[k]) != tags(d[k]):
                problems.append(f"{lang}: markup differs in {k}")
            if not d[k].strip():
                problems.append(f"{lang}: empty {k}")
        bundle[lang] = {k: d[k] for k in en if k in d}
    if problems:
        sys.exit("BUILD STOPPED\n" + "\n".join(problems))

    payload = json.dumps(bundle, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    page = html.replace("<!--I18N_INLINE-->", f'<script type="application/json" id="i18n-data">{payload}</script>')
    head, body = page.split("</style>", 1)
    OUT.write_text("<!doctype html>\n<html lang=\"en\" dir=\"ltr\">\n<head>\n<meta charset=\"utf-8\">\n"
                   "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n"
                   + head + "</style>\n</head>\n<body>\n" + body.lstrip("\n") + "\n</body>\n</html>\n", encoding="utf-8")
    print(f"built {OUT.name}: {len(en)} keys, English + {', '.join(LANGS)}")


if __name__ == "__main__":
    main()

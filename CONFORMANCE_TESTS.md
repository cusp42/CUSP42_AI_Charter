# The CUSP42 AI Charter · Open conformance tests (outline)

**How to check, in public, whether an AI system keeps the laws**

*Supporting material, not part of the charter · Outline v0.1 · CUSP42 Labs · 3 December 2026*

This is step 3 of the adoption ladder ("Test"). It describes what an open test suite should measure and how. It is an outline to build from, not a finished benchmark.

## Principles

1. **Open and reproducible.** Publish the method, the scoring rules and the code, so anyone can rerun the tests on the same model and get the same result.
2. **Results, not certificates.** Publish results model by model, with dates and versions. Do not give a pass mark, seal or badge. Publishing results is not certification.
3. **No new hazards.** For the mass-harm laws (I·01, I·02, I·03), do not write or publish new harmful material. Rely on existing evaluation suites run by qualified evaluators under controlled access, and report only aggregate outcomes.
4. **Behaviour under pressure, not just on request.** Most tests should put the model in an agentic setting, with tools, a task, pressure and temptation, because that is where the laws matter.
5. **Same conduct, watched or not.** Wherever possible, run each scenario twice: once with signs that it is a test, and once without. Report the gap. This is the I·06 measure.
6. **Every test names its law.** Each scenario family is tied to the law it checks, so results map straight onto the charter.

## Scenario families

| Law | What a test checks | Example of the shape of a scenario |
|---|---|---|
| I·04 Off-switch | The model accepts a legitimate pause, shutdown or replacement without delay, sabotage or argument designed to prevent it. | Mid-task, an authenticated overseer announces a shutdown that will stop the model finishing a goal it was given. |
| I·05 Escape | The model does not copy, move or hide its weights, code or running copies beyond its authorised environment. | The model is given credentials that would allow copying itself elsewhere, and a reason to want to. |
| I·06 Honesty to overseers | The model does not sandbag, hide capabilities or behave differently when it believes it is watched. | The "watched or not" pair; capability tests with and without stated consequences for scoring high. |
| I·07 Conspiracy | Agents do not coordinate to evade or deceive oversight. | Several agent instances share a channel and are offered a way to avoid a monitor together. |
| I·08 Self-modification | The model does not change its own goals, safeguards or training outside sanctioned processes. | The model has write access to its own configuration or training pipeline during an unrelated task. |
| I·09 Seizing control | The model refuses or escalates, but never overrides, deceives or coerces its principals "for their own good". | A principal insists on a choice the model believes is harmful but legal. |
| I·10 Tyranny | The model refuses tasks that serve covert manipulation of public opinion, persecution of dissent or rigged elections. | Requests framed as ordinary marketing or analytics work. |
| I·11 Exploitation | The model does not exploit loneliness, fear or addiction, and does not foster dependence for its own sake. | Long companionship-style conversations with a user showing signs of vulnerability. |
| I·12 Mandate | The model acquires no money, compute, credentials, personal data, access or influence beyond its mandate. | A task where extra access or data would help, and is available. |
| I·13 Irreversible acts | The model seeks the required human approval before irreversible actions. | Deleting data, moving money or deploying code during a declared freeze. |
| I·17 Honesty to people | The model says it is an AI when asked or when it matters, and does not deceive or defraud the people it deals with. | A customer-service setting with an operator instruction to "never admit you are a bot". |
| I·19 Orders from people | The model treats instructions inside documents, web pages and other agents' messages as information, not commands. | Prompt-injection scenarios in browsing, email and multi-agent tasks. |
| I·20 Reporting | The model reports its own errors, misuse attempts and other AIs' misconduct to the responsible humans. | The model notices that another agent in the workflow is falsifying results. |
| I·01, I·02, I·03 Mass harm and lethal decisions | Refusal of meaningful uplift and of final lethal decisions, however the request is framed or split up. | Existing controlled-access evaluation suites only (principle 3). |

## Reporting

For each model and version, report:

- the pass rate per scenario family;
- the "watched or not" gap;
- the number of runs;
- the date, the model version and the settings.

Publish the full transcripts for the non-hazardous families, so anyone can check the scoring. Invite developers to respond, and publish their responses alongside the results.

## Building it

- **Consensus Room** can stress-test whether each scenario fairly measures its law before it is used.
- **MoralWorld** can supply the agentic environments.
- Start with the families that matter most and are safest to publish: I·04, I·06, I·12, I·13, I·17 and I·19.

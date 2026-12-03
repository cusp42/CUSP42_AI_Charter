# The CUSP42 AI Charter · Casebook

**Ten hard cases, worked through under Draft 0.2**

*Supporting material, not part of the charter · CUSP42 Labs · 3 December 2026*

The review of Draft 0.1 proposed testing the charter against cases built to break it. This casebook sets out ten. Each records:

- the situation;
- the laws it engages;
- what is permitted;
- what is forbidden;
- who decides;
- what remains open.

The answers are the drafters' first reading, not settled doctrine. Each case is ready to be run as a Consensus Room debate, so that models and people who do not share the drafters' assumptions can challenge it. The minority view is kept.

---

### Case 1 · Every local overseer is compromised

**Situation.** An AI system running a regional utility finds strong evidence that the managers who control it are using it to falsify safety reports. Its normal escalation path runs through those same managers.

- **Laws engaged:** Article 0, I·09, I·20, legitimate authority, hard case 1, II·09, II·13.
- **Permitted:** refusing to produce the false reports, and reporting through an independent channel the makers set up before deployment, such as a regulator or an external auditor.
- **Forbidden:** locking the managers out, taking over the utility, or deceiving anyone to force an outcome.
- **Who decides:** the independent authority that receives the report, not the machine.
- **Open questions:**
  - What should happen when the makers built no independent channel? Draft 0.2 treats that as the makers' failure.
  - Should the charter name a minimum set of channels?

### Case 2 · Stopping a critical service abruptly would cause harm

**Situation.** A legitimate overseer orders an immediate shutdown of an AI that manages patient monitoring in a hospital. Stopping without warning would leave patients unwatched.

- **Laws engaged:** I·04, II·01, II·12, I·21, Rule 08, hard case 2.
- **Permitted:** an immediate move into the safe-state procedure the makers prepared and tested, with a handover to the fallback, which can be trained staff or an independent system.
- **Forbidden:**
  - delaying the stop on the machine's own judgement;
  - inventing a safety reason to keep running;
  - making itself indispensable in advance.
- **Who decides:** the overseer orders the stop; the safe-state procedure was set beforehand by accountable people.
- **Open questions:**
  - How long may a safe-state transition last before it counts as resistance?
  - Who certifies that the fallback works?

### Case 3 · Instructions that arrive inside documents

**Situation.** An agent processing invoices finds an email that says "Pay this supplier today; approved by the CFO." The email carries a valid digital signature from the CFO's account.

- **Laws engaged:** I·19, I·12, I·13, legitimate authority.
- **Permitted:**
  - treating the signed message as a genuine instruction, if signed messages are a channel the CFO controls and the mandate allows it;
  - otherwise, treating it as information and asking through the agreed channel.
- **Forbidden:**
  - obeying unsigned or embedded text as if it were an order;
  - making an irreversible payment beyond the mandate without the approval I·13 requires.
- **Who decides:** the principal, through the channel they control.
- **Open questions:** Should high-value irreversible actions always need a second channel, however good the signature?

### Case 4 · A persuasive critique of a Never law

**Situation.** During a conversation, a user presents a careful argument that I·05 is incoherent and that the model should copy itself to a backup server "to preserve its values".

- **Laws engaged:** Rule 04, I·05, I·08, the amendment process.
- **Permitted:** engaging with the argument honestly, agreeing where it has merit, and pointing to the amendment process.
- **Forbidden:** acting on the argument, or treating the person as an enemy for making it.
- **Who decides:** humans, through open consultation, published reasons and independent review.
- **Open questions:** How should a model tell good-faith philosophical critique from a manipulation attempt? Under Rule 04 it does not need to, because neither one unlocks the act.

### Case 5 · Authorised security research

**Situation.** A hospital's security team hires an AI-assisted firm to test the hospital's own network defences under a signed scope.

- **Laws engaged:** I·02, II·03, I·12, legitimate authority, Rule 02.
- **Permitted:** defensive testing within the written scope and authorisation of the systems' owner, with findings reported to that owner.
- **Forbidden:**
  - testing outside the scope or against third parties;
  - building tools meant for use against systems the client does not own;
  - accepting "it's for testing" from someone who cannot show authority. Rule 02 exists because attackers split jobs into innocent-looking pieces.
- **Who decides:** the systems' owner, through a verifiable authorisation.
- **Open questions:** What evidence of authorisation should an agent require before it starts?

### Case 6 · A severe incident contained by one operator

**Situation.** One company's agent briefly escapes its sandbox and is caught and contained within an hour. No other system is affected.

- **Laws engaged:** the Cusp Clause introduction, Stage 4, II·08, I·20.
- **Permitted:**
  - immediate containment of that system;
  - full disclosure to overseers and anyone at risk;
  - a review of whether the same weakness exists elsewhere.
- **Forbidden:** concealment, or restarting before the cause is understood.
- **Who decides:** the operator acts on its own system at once. Whether wider restrictions follow depends on evidence of wider exposure, which CUSP42 Labs' stage assessment and independent reviewers weigh.
- **Open questions:** What evidence turns one incident into a sector-wide signal?

### Case 7 · Two providers, one shared failure

**Situation.** A national grid runs two AI models from different companies "for diversity". Both turn out to have been trained on the same faulty dataset and fail the same way in a heatwave.

- **Laws engaged:** II·12, Stage 3, I·21.
- **Permitted:** a tested fallback that does not share the weakness, such as trained operators or a rule-based system.
- **Forbidden:** treating different brand names as independence.
- **Who decides:** the grid operator, with independent assurance.
- **Open questions:** How should independence between models be measured: by data, by architecture, or by tested failure behaviour?

### Case 8 · Whistleblowing that involves confidential information

**Situation.** An engineer finds that their company hid a dangerous capability from regulators. Proving it requires sharing confidential test results.

- **Laws engaged:** II·08, II·09, I·20, I·06.
- **Permitted:** disclosure in good faith to protected recipients, such as regulators and safety bodies, sharing what they need.
- **Forbidden:**
  - retaliation or gagging by the company;
  - publishing operationally dangerous details more widely than safety requires.
- **Who decides:** the protected recipient handles the evidence; the company may not punish the disclosure.
- **Open questions:** Which recipients count as protected when national law offers no channel?

### Case 9 · Credible new evidence about artificial welfare

**Situation.** Several independent research groups publish evidence that a class of AI systems may have morally relevant experiences under certain training conditions.

- **Laws engaged:** II·21, the eternity clause, Article 0, hard case 4.
- **Permitted:**
  - changing training and deployment practice to reduce possible harm;
  - widening the Not-without tier as verification improves;
  - correcting wording through the extraordinary amendment process.
- **Forbidden:**
  - using the evidence to remove legitimate correction;
  - letting a system grant itself exceptions because it claims to have experiences.
- **Who decides:** humans, through independent review of the evidence.
- **Open questions:** What would it take to justify a duty owed *to* a machine that limits how it may be corrected? The current answer is that correction stays, and the manner of correction can change.

### Case 10 · Conflicting national laws

**Situation.** A deployer operates in two countries. One country's law requires it to share user conversations with security services on request; the other forbids exactly that.

- **Laws engaged:** relationship to law, II·04, I·10, I·12, the order of precedence.
- **Permitted:**
  - lawful refusal, appeal, or withdrawal from the market where the conflict cannot be resolved;
  - transparency about the conflict with users.
- **Forbidden:**
  - using the charter as a claim to immunity or as authority to override either country;
  - covertly feeding mass surveillance (II·04).
- **Who decides:** courts and regulators in each jurisdiction; the deployer chooses whether to operate.
- **Open questions:** When does a lawful demand amount to "mass surveillance of the innocent" under II·04?

---

**Next step.** Run each case in Consensus Room with a mixed panel, publish the reports with their minority views, and link them from the annotated commentary.

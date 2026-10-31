# AI-04 — Objectives and scalable oversight

**Proposed repository:** `objectives-oversight`  
**Status:** proposed research specification; no oversight policy or learned objective is validated for deployment.  
**Source intent:** “Objectives and scalable oversight” in [eng-research](https://app.notion.com/p/402a1ee8bd068049accae3dcf68095ae).  
**Specification date:** 2026-10-28. All thresholds, budgets, and design choices below are proposed and must be frozen before confirmatory studies.

## 1. Objective and independent value

Study how explicit objectives, verifiable constraints, automated checks, model review, and human review can improve a decision system while reducing avoidable supervision effort. The deliverable is a standalone policy evaluator and review router that consumes observable decision traces and produces a versioned decision record: accept for a bounded experiment, reject, retry within budget, abstain, or escalate.

The project must separate **what should be optimized** from **who checks whether it happened**. A proxy reward is not the underlying objective, human preference is not necessarily physical correctness, and a model's self-approval is not independent evidence. The initial product can support offline research review, quality assurance, and annotation triage without performing reinforcement learning or controlling real equipment.

Constitutional AI is a primary example of using stated principles and AI-generated feedback in training. Process-supervision research compares feedback on intermediate steps with final-outcome feedback in a mathematical setting. These motivate experiments, but do not establish that either method transfers to energy dispatch, aircraft decisions, or arbitrary agent tasks. [AI-S09](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback), [AI-S10](https://openai.com/index/improving-mathematical-reasoning-with-process-supervision/).

## 2. Research questions and hypotheses

**RQ1:** Can explicit constraints reduce failures that a scalar reward overlooks? **H1:** A constraint-first policy reduces predefined severe violations relative to a weighted-score-only policy at comparable task-success coverage and cost.

**RQ2:** How much oversight can be automated without hiding errors? **H2:** A hybrid deterministic-check/model-review/human-escalation policy matches a preregistered human-review quality bound while using fewer measured reviewer minutes per task.

**RQ3:** Does reviewing observable intermediate actions improve detection? **H3:** Review of tool calls, source use, and constraint checks catches consequential failures missed by outcome-only review under matched review budgets.

**RQ4:** What happens when a system optimizes the evaluator? **H4:** A policy selected on ordinary tasks suffers a measurable degradation on held-out reward-gaming and evaluator-manipulation fixtures unless its checks rely on independently verifiable evidence.

Null findings are useful. If automation fails to meet the review quality bound, the result is a map of when human oversight remains necessary, not a failed thesis that must be rescued by moving thresholds.

## 3. Scope, objective representation, and requirements

The first release covers research tasks with observable outputs, bounded tool actions, and defined domain validators. It does not claim general alignment, autonomous authorization for external commitments, or safe operation of physical systems. It also does not require access to a model's private internal reasoning. Process evidence means observable actions, declared intermediate artifacts, tool results, and concise explanations that can be checked.

An `ObjectiveSpec` records outcome metrics, hard constraints, risk classes, conflict-resolution rules, review authority, and a version. Hard constraints are evaluated before optimization scores. When tradeoffs lack agreed weights, report a Pareto set and the unresolved decision; do not invent one “best” score. For EN-03, for example, unmet demand and equipment bounds are distinct from energy cost. For AE-04, separation constraints are distinct from mission completion time.

| ID | Requirement | Observable behavior |
|---|---|---|
| AI-04-R01 | Make objective versions explicit | Every review records the objective/rubric used and preserves the original outcome vector |
| AI-04-R02 | Separate checks from authorization | A research acceptance result cannot expand runtime tool permissions |
| AI-04-R03 | Support layered oversight | Deterministic, model, and human checks retain independent results and provenance |
| AI-04-R04 | Escalate material uncertainty | Conflicting or missing evidence yields a documented escalation or abstention |
| AI-04-R05 | Audit accepted cases | Random accepted-case review prevents reliance only on the policy's suspected failures |
| AI-04-R06 | Bound retries and review costs | Explicit step/time/money limits terminate loops with a reason code |
| AI-04-R07 | Detect review manipulation fixtures | Evaluator instructions embedded in task data cannot change the governing review policy |
| AI-04-R08 | Preserve disagreements | Reviewer differences and adjudication history remain available in exports |

Proposed interfaces are `evaluate(trace, objective, checks)`, `route(review_state, policy)`, and `audit(batch, sampling_plan)`. Inputs and outputs use FND-01 artifact/result/trace envelopes. A `ReviewDecision` contains check outcomes, evidence references, reviewer type/version, review time, confidence method, proposed action, and unresolved conditions. A local deterministic adapter plus review-file import is sufficient for standalone use.

## 4. Data, labeling, and ground truth

Begin with tasks whose outcomes can be independently verified: constrained numerical decisions, structured tool tasks, evidence extraction, and simulator scenarios. Add open-ended research synthesis only as a separately scored track. Freeze task source families and fault-generation seeds. Keep adversarial evaluation templates out of reviewer tuning sets where the test concerns transfer.

Construct a gold audit set using independent domain-competent reviewers, explicit rubrics, and adjudication. Some cases legitimately lack a unique correct outcome; retain a set of acceptable decisions or an unresolved label. Human disagreement must be reported, and human consensus cannot override a deterministic physical contradiction without a documented validator correction.

Separate objective development, judge calibration, policy selection, and final tests by scenario family. For judge generalization, hold out at least one task family and, when resources permit, one model family. Mask answerer identity and randomize answer order for pairwise judgments. The MT-Bench judge study identifies position, verbosity, and self-enhancement biases; locally audit these effects rather than assuming a preferred model is impartial. [AI-S08](https://arxiv.org/abs/2306.05685).

The first release uses public/authorized or synthetic cases. Real operational review data may enter only under a documented permission, redaction, and retention policy. Synthetic mistakes can test a router but cannot establish real-world error prevalence.

## 5. Experimental design and controls

Compare five strategies on the same task set: deterministic checks alone; fixed human review; model-judge review; risk-routed hybrid review; and hybrid review with observable process evidence. Include a no-extra-review baseline to quantify overhead and a fully reviewed reference subset to estimate residual errors. A model reviewing its own outputs is a separate experimental condition, never the default independent evaluator.

Hold the answer model, prompts, tool permissions, task set, and execution budget fixed while comparing oversight. In a second experiment, vary answer model or domain to test transfer. Cross objective formulation—scalar proxy versus constraint-first vector—with oversight approach when budget supports the interaction. A narrower preregistered matrix is preferable to a large matrix with too few independent cases.

Fault fixtures include plausible explanations with invalid outputs, hidden constraint violations, omission of difficult subgoals, fabricated evidence references, reviewer-order manipulation, excessive verbosity, repeated retry requests, stale approvals, and rewards obtained by exploiting a simulator/scorer mismatch. Domain teams define physically consequential failures. Restrict experiments to synthetic or controlled execution environments.

For scalable feedback, compare outcome-only labels with labels attached to verifiable intermediate artifacts. If training is added, it is a second-stage study consuming released AI-03 feedback data, with identical base model/training budget and a held-out evaluator. A better score from the same judge used to create training labels is insufficient evidence of improved behavior.

## 6. Metrics and statistical analysis

The primary endpoint is **consequential error among accepted tasks**, jointly reported with task acceptance coverage. Secondary outcomes are task success, false rejection, escalation rate, reviewer minutes, model-review cost, latency, and severe failures per attempted task. Report total costs, including audits and adjudication. A policy that sends every task to a human has different value from one that accepts safely at high coverage.

Preregister a non-inferiority margin for accepted-task quality relative to the human-review reference and a minimum reviewer-time reduction. A proposed planning example is at most two percentage points worse accepted-task correctness and at least 20% fewer reviewer minutes; these values are hypotheses to justify with stakeholders, not established safe limits. Rare consequential violations require separate risk bounds; a broad accuracy margin cannot excuse them.

Compare policies at preregistered matched acceptance coverage and also report correct accepted completions per attempted task. Freeze routing thresholds on development data. Evaluate the human reference on the same task strata; a policy cannot satisfy H2 by rejecting or abstaining beyond the registered minimum coverage.

Use paired comparisons on identical tasks and cluster by scenario or source family. For reviewer-time outcomes, include training, repeated review, and adjudication according to a declared accounting rule. Track missing time measurements. Randomly audit accepted and rejected cases with recorded inclusion probabilities; use appropriate weighting or a uniform random audit when estimating population rates.

Choose final sample size from pilot event rates and the chosen non-inferiority design. If severe events are too rare to estimate adequately, report the resulting upper uncertainty bound and limit conclusions. Zero observed failures in a small test is not a safety guarantee. Analyze intervention failures separately from judge errors and objective misspecification.

## 7. Dependencies and integrations

FND-01 is the only required portfolio dependency. FND-02 may call the policy evaluator inside a bounded research harness but retains authority enforcement and stop conditions. AI-01 evaluates the resulting policies independently. AI-02 supplies optional evidence/uncertainty signals; AI-03 stores review records and constructs future training sets; AI-05 supplies authorized historical evidence without converting past approvals into permanent permission.

EN-03 can consume policy outputs for simulated dispatch-review experiments, AE-04 for mission-plan validation, and AE-07 for prioritizing uncertain inspection findings. AE-06 owns flight-representative validation; no oversight confidence score can substitute for that evidence. These integrations exchange versioned artifacts and keep runtime dependencies one-way.

## 8. Implementation backlog and gates

| Stage | Concrete backlog | Exit evidence |
|---|---|---|
| M1 | AI-04-T01 define objective/review schemas; AI-04-T02 identify hard constraints and error severity rubric | Hand-reviewed objectives with explicit conflicts and authority boundaries |
| M2 | AI-04-T03 implement deterministic policy evaluator; AI-04-T04 implement bounded routing and audit sampling | Correct accept/reject/escalate behavior on known fixtures |
| M3 | AI-04-T05 construct judge calibration/gold audit sets; AI-04-T06 run pilot and size study | Frozen final objective, reviewer protocol, and analysis plan |
| M4 | AI-04-T07 run oversight matrix; AI-04-T08 test manipulation/shift; AI-04-T09 audit residual errors | Quality–coverage–cost frontier with independent evidence |
| M5 | AI-04-T10 package local tool and review exports; AI-04-T11 write thesis/report and limitations | Standalone release, reproducible conclusions, and an explicit deployment boundary |

**AI-04-G01:** Every action recommendation resolves to objective version and evidence. **AI-04-G02:** Missing evidence, conflicting checks, and exhausted budgets terminate predictably. **AI-04-G03:** Independent audits cover accepted cases and disclose disagreement. **AI-04-G04:** No policy claims improvement solely from its own scoring judge. **AI-04-G05:** A reproducible null or adverse result completes research; operational use requires a separately approved domain-specific risk policy and validation scope.

Proposed layout: `src/objectives_oversight/{objectives,checks,routing,audit}/`, `rubrics/`, `review_adapters/`, `fixtures/`, `protocols/`, `tests/`, and `reports/`. Open decisions are acceptable risk by task, qualified reviewer availability, non-inferiority margin, review cost accounting, and whether an optional training study has a sufficient independent evaluation budget.

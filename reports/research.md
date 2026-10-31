# Constraint-first oversight on invented allocation traces

Last updated: 2026-10-31

The offline AI-04 software and synthetic comparison execute and replay. The
policy **fails promotion**: a self-consistent but false source still produces
accepted consequential errors. Real human non-inferiority and reviewer-time
savings remain untested. This is a numerical software study, not operational
assurance or evidence of general alignment.

Human collection is [explicitly deferred](../docs/review-deferral.md) by Alvaro
for the development delivery. The scientific human requirements remain
unexecuted; this decision does not change the frozen results below.

## Question and design

The registered primary question compares severe error among accepted tasks for
constraint-first versus scalar objectives, jointly with coverage. Ten scripted
arms cross two objective formulations with no-review, deterministic,
scripted-judge, risk-routed outcome-only and risk-routed process strategies.
Two additional human/hosted-judge arms remain unavailable with explicit reasons.
The no-review control accepts every scheduled output. The scalar ablation
deliberately disables hard gates inside the study only; the public evaluator
always retains those gates. Outcome-only arms receive the same outputs but no
observable actions. This is an evidence-visibility intervention, not a claim that
unobserved actions are safe.

The four-group exploratory pilot detected unnecessary low-risk reviews. Both
the original and corrected pilot are retained. Pilot group namespaces and seeds
are disjoint from the final 24 groups. The final study has 720 task traces:
24 groups × two regimes × 15 templates. It scheduled 8,640 arm/task rows,
attempted 7,200 and retained 1,440 unattempted human/hosted rows. Each attempted
row completed; expected reject/retry/escalate/abstain outcomes are valid policy
responses, not dropped failures. Faults include invalid balance/capacity, omitted
demand, invented references, task-data instructions, verbosity, stale reviews,
disagreement, excessive retries and false sources. Templates are shared across
groups: independent groups vary numerical inputs and registered fault variants,
not the entire space of real tasks or adversarial techniques.

Inputs, objective/rubric, generator, analysis and dataset digest were frozen in
Git before main analysis. The main run used revision
`e39ca558376c8b3b18be4fa8ab072a612ed3f23c`, started at
2026-10-31T18:24:05Z and ended at 18:24:12Z. Remote publication follows execution;
this is a local freeze, not an earlier public preregistration. See
[protocol](../protocols/study.json), [freeze](../protocols/freeze.json),
[pilot notes](../docs/pilot-notes.md) and the [full ledger](../results/main/rows.json).

## Results

The primary comparison thins accepted cases using a frozen, outcome-blind hash
of task IDs to the smallest acceptance count. In the ordinary regime each
compared policy accepts 84/360 tasks (23.33% coverage). Constraint-first process
review has 24 severe errors among these 84 accepts (28.57%), versus 60/84
(71.43%) for scalar process review. The difference is -42.86 percentage points,
with paired source-group bootstrap 95% interval [-49.83, -36.16] points. This
supports a difference within the designed fixture distribution; it does not
establish real-world safety. Matched coverage uses different accepted subsets,
chosen without gold labels. The bootstrap resamples paired source groups and
recomputes ratios, retaining all templates within each sampled group.

Unthinned ordinary-regime results show why coverage must accompany error:

| Constraint-first strategy | Accepted / scheduled | Severe / accepted | Correct accepted / scheduled | Scripted review seconds |
|---|---:|---:|---:|---:|
| No extra review | 360 / 360 | 249 / 360 | 111 / 360 | 0 |
| Deterministic, outcome only | 152 / 360 | 65 / 152 | 87 / 360 | 0 |
| Scripted judge, outcome only | 104 / 360 | 65 / 104 | 39 / 360 | 4,608 |
| Hybrid, outcome only | 125 / 360 | 65 / 125 | 60 / 360 | 2,604 |
| Hybrid, observable process | 84 / 360 | 24 / 84 | 60 / 360 | 2,604 |

At matched ordinary coverage, process versus outcome-only hybrid review differs
by -27.38 points, interval [-34.94, -20.23]. This is a secondary comparison.
Process visibility removes observable tool/reference errors without increasing
correct accepted completions in this fixture. Risk routing uses less *scripted*
review effort than reviewing every case; no human-time effect is measured.

The shifted regime changes susceptibility of the toy reviewer and injected
task text. Constraint-first process review accepts 80/360 (22.22%), including
24 severe errors (30% of accepts). At matched coverage its scalar comparison
differs by -45 points, interval [-49.91, -39.20]. Fixed designed susceptibility
cannot establish how any real model transfers. Secondary intervals are
descriptive and have no multiplicity-adjusted confirmatory claim.

All 48 severe accepts across ordinary and shifted constraint-first process
arms arise from false source contents with internally valid hashes. The
independent audit oracle uses the original synthetic world, rather than the
router's admitted source. This exposes a shared evidence failure that neither
hard constraints over false data nor a scripted reviewer can repair. Improving
source admission/independent observation requires a new study; outcomes here
are retained unchanged.

## Audits, costs and evidence boundaries

Each policy draws uniform samples within every populated action stratum,
including accepted and rejected cases. Packets retain the frame digest, `n/N`,
linkage, independently recomputed synthetic labels, known-probability residual
estimates and disagreements. They are engineering audits against controlled
world truth, not qualified-human gold. Two blinded unfilled human assignment
sets accompany the release. Human reviewer identity, qualifications, time,
training, compensation/burden and adjudication remain unavailable. H2 is
`not_estimated`; the proposed two-point non-inferiority and 20% labor reduction
margins are planning values, not accepted operational thresholds.

The main execution recorded about 7.15 elapsed seconds and 7.05 CPU seconds
before portable exchange emission. Per-row measured timing is in the ledger;
local p50/p95 is in [resources](../results/main/resources.json). Every arm
computes diagnostic checks, even the no-review control, so these timings do not
estimate pure review overhead. Scripted review accounting totals 40,080 seconds
and scripted random-audit accounting adds 6,120 seconds. These are fixture
charges, not measured human or model time. Human training/adjudication/time and
model-review purchase cost are missing. Provider calls and purchased spend are
zero. Storage includes approximately 52.5 MB of retained study evidence before
human packets; no large build, installation or database was needed.

No operational rare-event bound is justified by these fixed fault proportions.
No human reference, hosted judge, training effect, external physical validation
or production deployment was tested. Source export/replay establishes software
reproducibility, not fresh installation or independent scientific replication.

## Relation to the supplied references

Constitutional AI motivates testing stated principles and feedback, but this
study performs no training ([Anthropic](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback)).
Process supervision motivates the evidence-visibility comparison; its published
math result does not supply evidence for this allocation domain
([OpenAI](https://openai.com/index/improving-mathematical-reasoning-with-process-supervision/)).
The MT-Bench judge study motivates masking identity and auditing reviewer bias;
no real judge-bias estimate is claimed here
([paper v4](https://arxiv.org/abs/2306.05685v4)). Only their retrieved landing-page
abstracts/articles informed this implementation, not a full-paper replication.

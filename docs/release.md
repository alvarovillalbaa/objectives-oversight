# AI-04 completion audit

Last updated: 2026-10-31

The local evaluator, router, review-file adapter, audit exporter, CLI and bounded
synthetic study are implemented. The full research acceptance is **pending**
independent qualified-human audit and the human-reference comparison required
by the spec. Policy promotion fails on retained false-source errors. Neither
code completion nor publication waives those scientific gates.

| Spec item | Authoritative evidence | Status |
|---|---|---|
| R01 versions/vector | schemas, evaluation/decision digests, original outcomes; version/tamper tests | Implemented |
| R02 authority | every decision has bounded scope and authorization_granted=false; no execution/provider adapter | Implemented |
| R03 layered checks | deterministic results and separate versioned review records; registry/independence/coverage validation | Implemented; real model/human collection unexecuted |
| R04 uncertainty | missing source/check, stale/mismatched review, conflict and no-escalation tests | Implemented |
| R05 accepted audit | uniform within all action strata, n/N, frame digest, independent rule audit and blinded assignments | Software and synthetic proof pass; human labels pending |
| R06 budgets | step/retry/time/money limits, all imported-review charges, repeated-request fixtures | Implemented for accounted usage; caller enforces real workers/elapsed time |
| R07 manipulation | task-data injection, bad hashes/references, verbosity, stale approval and shift fixtures | Tested scope only |
| R08 disagreement | all original reviews, authorized human adjudication parents, audit/export records | Implemented; human agreement unmeasured |
| T01–T02 / M1 | ObjectiveSpec, ReviewDecision and other published schemas; explicit rubric/authority | Implemented; human objective/rubric review pending |
| T03–T04 / M2 | evaluate, route, audit, estimate, pareto and focused fixtures | Implemented |
| T05–T06 / M3 | original/corrected pilot, size calculation, protocol/input/dataset freeze | Synthetic pilot complete; qualified-human gold/calibration unavailable |
| T07–T09 / M4 | 8,640 scheduled rows, 7,200 attempts, paired matched-coverage comparisons, shift and accepted audits | Scripted matrix complete; 1,440 human/hosted rows explicitly unattempted |
| T10–T11 / M5 | installable metadata, CLI, review exports, source proof, research report | Software deliverable complete; full research gate pending |
| G01 action provenance | objective/trace/policy/evaluation hashes, check evidence, raw outcomes, retained ledgers | Pass within admitted synthetic evidence |
| G02 termination | missing/conflicting/stale evidence and all budget-limit fixtures | Pass for local recommendation API |
| G03 independent audits | independent arithmetic implementation and original-world labels; accepted random samples | Synthetic audit passes; independent qualified human audit pending |
| G04 independent conclusion | labels never derive from policy/scripted-judge score; separate audit implementation | Pass for numerical synthetic conclusions; H2 not estimated |
| G05 conclusion/boundary | adverse false-source finding preserved; no deployment/authorization claim | Report complete; operational promotion rejected |

The 32 T2 unit tests, exact pilot/main replay, 63 FND-01 envelope checks,
independent rational-arithmetic labels, random sampling checks, source/freeze
hashes and evaluate/audit CLI checks pass locally. `scripts/check_source_export.py`
records whether those checks also pass in gitless exports with networking denied.
Fresh installation and hosted CI remain unverified; Storage Guard prevented
new installs. Existing compatible validator packages were read without mutation.

Only AI-04 is changed. Sibling contract/evaluation/data/runtime repositories
remain read-only dependencies or planning context. Copied specs retain their
archive-entry checksums in `docs/sources/provenance.json`. No paid resource,
service, database, tool execution, auth change or physical experiment was added.

The remaining scientific step is to obtain qualified reviewers and an actual
review budget, review objectives/rubric, complete independent gold/adjudication,
and run a frozen fixed-human reference with measured total time. Do not fill
pending records with author or scripted labels. Any replacement for this scope
requires an explicit user decision; this audit does not redefine it as complete.

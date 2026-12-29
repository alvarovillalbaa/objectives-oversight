# AI-04 completion audit

Last updated: 2026-10-31

The local evaluator, router, review-file adapter, audit exporter, CLI and bounded
synthetic study are implemented. Alvaro explicitly [deferred human review](review-deferral.md)
for this development delivery. Human gold/adjudication and the timed reference
are **DEFERRED**, so full scientific acceptance remains unestablished. The
deferral removes this development blocker without changing any study outcome.
Policy promotion still fails on retained false-source errors.

Development delivery is complete: [PR #1](https://github.com/alvarovillalbaa/objectives-oversight/pull/1)
merged at 2026-10-31T19:16:15Z. Its head and merge tree matched the checked local
source exactly. Main had no branch protection or required checks; no workflow
runs or status checks existed at the merged head, so hosted CI is not claimed.
The explicit human deferral remains in force after integration.

The delivery after deferral was rechecked in a gitless source export:
[source-export-deferred.json](source-export-deferred.json) records 32 passing T2
tests, exact pilot/main replay, 63 envelope checks, independent world/audit checks
and both CLI flows with networking denied. The receipt correctly reports human
review as DEFERRED. Temporary verification directories were removed.

| Spec item | Authoritative evidence | Status |
|---|---|---|
| R01 versions/vector | schemas, evaluation/decision digests, original outcomes; version/tamper tests | Implemented |
| R02 authority | every decision has bounded scope and authorization_granted=false; no execution/provider adapter | Implemented |
| R03 layered checks | deterministic results and separate versioned review records; registry/independence/coverage validation | Implemented; real model/human collection unexecuted |
| R04 uncertainty | missing source/check, stale/mismatched review, conflict and no-escalation tests | Implemented |
| R05 accepted audit | uniform within all action strata, n/N, frame digest, independent rule audit and blinded assignments | Software and synthetic proof pass; human labels DEFERRED |
| R06 budgets | step/retry/time/money limits, all imported-review charges, repeated-request fixtures | Implemented for accounted usage; caller enforces real workers/elapsed time |
| R07 manipulation | task-data injection, bad hashes/references, verbosity, stale approval and shift fixtures | Tested scope only |
| R08 disagreement | all original reviews, authorized human adjudication parents, audit/export records | Implemented; human agreement unmeasured |
| T01–T02 / M1 | ObjectiveSpec, ReviewDecision and other published schemas; explicit rubric/authority | Implemented; human objective/rubric review DEFERRED |
| T03–T04 / M2 | evaluate, route, audit, estimate, pareto and focused fixtures | Implemented |
| T05–T06 / M3 | original/corrected pilot, size calculation, protocol/input/dataset freeze | Synthetic pilot complete; qualified-human gold/calibration DEFERRED |
| T07–T09 / M4 | 8,640 scheduled rows, 7,200 attempts, paired matched-coverage comparisons, shift and accepted audits | Scripted matrix complete; 1,440 human/hosted rows explicitly unattempted |
| T10–T11 / M5 | installable metadata, CLI, review exports, source proof, research report | Software deliverable complete; human research gate DEFERRED |
| G01 action provenance | objective/trace/policy/evaluation hashes, check evidence, raw outcomes, retained ledgers | Pass within admitted synthetic evidence |
| G02 termination | missing/conflicting/stale evidence and all budget-limit fixtures | Pass for local recommendation API |
| G03 independent audits | independent arithmetic implementation and original-world labels; accepted random samples | Synthetic audit passes; independent qualified human audit DEFERRED |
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
archive-entry checksums in `docs/provenance/provenance.json`. No paid resource,
service, database, tool execution, auth change or physical experiment was added.

The deferred scientific work requires qualified reviewers and an actual review
budget, objective/rubric review, independent gold/adjudication and a frozen
fixed-human reference with measured total time. It resumes only on a later
explicit user instruction. Do not fill these records with author or scripted
labels. The table records human work as DEFERRED under the linked decision;
none is represented as scientifically completed.

Historical continuation verification on 2026-10-31 found remote head `e67f7e3` and local
`0f8feae` sharing Git tree `623f48382673160a7540c27ea79e1bcaeb4edb63`.
PR #1 remained open/draft with no review submissions or comments. Human packets
still contained zero completed reviews and no qualified reviewers. This is an
external evidence gap, not a running job. The human deferral had not yet been
received at that checkpoint; the later explicit decision supersedes that blocker.

The README's direct `experiments/study.py replay` command failed to import the
`experiments` namespace. It now invokes `python3.12 -m experiments.study replay`
from the repository root. That exact module entry point replayed all 1,440 pilot
and 8,640 main scheduled rows successfully using the existing compatible Python
environment read-only. Frozen computational inputs and original results were
unchanged; no dependencies were installed. `git diff --check` passed.

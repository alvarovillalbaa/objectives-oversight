# Pilot evidence

Last updated: 2026-10-31

The first four-group synthetic pilot scheduled 1,440 rows, attempted 1,200 and
retained 240 unavailable human/hosted-review rows. The full ledgers and audit
packets are retained under `results/pilot-initial/`. Code and study inputs were
uncommitted relative to the reported root revision; the following preservation
commit captures them before any correction. This is exploratory evidence only.

Inspection found the hybrid adapter importing a scripted review even for low-risk
tasks. Routing was bounded, but this did not implement risk-based review effort.
The corrected pilot only requests scripted reviews in the registered high-risk
stratum. It reuses the same four groups for debugging; it is not an independent
sample or additional confirmatory evidence. Main groups use a separate namespace
and seed after protocol/input freeze.

Environment checks initially failed because default Python lacked jsonschema,
then because a Python 3.11 package path shadowed standard-library pathlib and
contained an incompatible native extension. No package was installed or modified.
A compatible existing Python 3.12 dependency directory was then read read-only,
appended after the standard library. All 30 focused T2 tests passed. These
environment failures are not study outcomes or successful fresh installation.

Storage Guard reported 19.9 GiB free versus 30.1 GiB including reserve. No large
worktree, dependency installation, build, database or provider was created.
Research artifacts use compact JSON to bound local evidence; no histories,
environments or caches are copied into this repository.

The corrected pilot's ordinary matched-coverage difference was -0.353 with a
four-group bootstrap interval [-0.444, -0.302]. As a rough planning calculation,
interval width / 3.92 × sqrt(4) estimates a group-difference standard deviation
of 0.0729. A normal approximation at alpha=.05, power=.8 and a .05 difference
gives ceil(((1.96+.84)*.0729/.05)^2)=17 independent groups. The frozen final study
uses 24 groups, exceeding that exploratory approximation. Four pilot groups and
fixed templates cannot justify operational rare-event or human non-inferiority
power. Those claims remain unavailable regardless of synthetic sample count.

After the corrected pilot, matched-coverage paired ratio-bootstrap intervals
were added before final freeze. The original `analysis.json` is retained and
`analysis-final.json` records this added pilot analysis. Pilot result envelopes
still point to the original descriptive analysis. No final outcomes informed
this analysis amendment. Random thinning uses task IDs and a fixed seed, without
gold labels. The final confirmatory comparison uses the registered matched
coverage, while unthinned comparisons remain diagnostic.

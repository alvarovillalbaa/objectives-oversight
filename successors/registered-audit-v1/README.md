# Registered audit frames v1.0.0

This opt-in successor verifies complete audit packets against an explicitly
registered full decision frame before estimating a selected stratum. The
original 0.1 API, source, schemas, studies and outcomes remain unchanged.

The original estimator trusts packet linkage, frame counts and probabilities.
Removing one of two all-true selected labels' linkage rows changes its answer
from 1 to 0.5, while the original frame digest/counts remain unchanged. The
successor recomputes selection, blinding, frame counts and inclusion probabilities
from all registered decisions and refuses any packet mismatch. Decisions retain
their public schema projection and content digest; additional historical study
metadata is preserved and included in the full frame hash. These are unsigned
content identities, not authentication of decisions or reviewer independence.

The Python entrypoints are
`registered_audit(batch, plan)` and
`registered_estimate(packet, batch, plan, labels, stratum)`.
The plan has exactly `version: ai04-audit-plan-1.0.0`, integer `seed`, positive
integer `per_stratum` and `expected_decision_frame_sha256`. Obtain the latter
with `frame_digest(batch)` when registering the complete frame. Hashes cannot
discover omitted decisions or prove that registration preceded outcomes.
Frame order does not affect sampling. Duplicate, altered or omitted decisions
cannot silently inherit the original registration.

Labels map selected audit IDs to booleans. All selected labels in the requested
stratum must be present; labels outside the packet and nonboolean labels are
refused. Other strata may remain unannotated, and no overall prevalence is
inferred from a single stratum. Human identity, annotation quality and physical
truth remain unverified. The original blinded packet still contains only audit
ID and trace hash.

For this existing uniform-within-stratum design, the Horvitz–Thompson total
divided by frame size equals the selected true count divided by sample count.
The successor computes that fraction with exact integers and emits a rational
witness. It separately retains `legacy_ht_float_estimate`; it does not clip
arbitrary estimates. Independent code review found the original float summation
could give 1.0000000000000002 for an all-true 11-of-12 sample. The exact version
returns 1. No confidence interval or population uncertainty method is invented.

From the owning repository with existing compatible dependencies:

```sh
PYTHONPATH=src:../research-contracts/src:.:successors/registered-audit-v1 python -m unittest discover -s successors/registered-audit-v1 -v
PYTHONPATH=src:../research-contracts/src python successors/registered-audit-v1/study.py --check
PYTHONPATH=src:../research-contracts/src python successors/registered-audit-v1/registered_audit.py --batch BATCH.json --plan PLAN.json --out NEW-PACKET.json
```

The CLI uses strict local JSON and refuses existing output files. No provider,
training, new environment or external service is required. The
[protocol](protocol.json), [source/input freeze](freeze.json) and
[first diagnostic](results/diagnostic.json) bind retrospective pilot/main
packet replay and the two constructed counterexamples. All labels remain
synthetic; deferred human review remains deferred. After first diagnostics,
computational changes require a new version and preserved source/result bindings.
No old consumer is automatically migrated.

The [verification receipt](../../docs/results/2026/11-16/registered-audit-v1-verification.json)
records tests, original study replay, preserved development failures and proof limits.

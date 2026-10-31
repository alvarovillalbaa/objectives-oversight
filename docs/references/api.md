# Offline review contract

Last updated: 2026-10-31

`evaluate(trace, objective, checks=())` verifies a synthetic allocation using the
built-in `allocation-v1` adapter, then evaluates declared constraints, required
source hashes and observable tool/source scope. Additional checks must refer to
present evidence and cannot override previous results. The original outcome
vector and objective digest remain available. Source hashes establish integrity,
not whether the source describes reality. The caller admits sources and controls
the objective, registry, review files and domain adapter; this is a local file
tool, not an authenticated reviewer service.

`route(state, policy)` takes that evaluation, review records, a logical validity
tick and previously charged usage. All imported reviews, including invalid or
stale ones, count toward step/time/money usage. Usage excludes these newly
imported reviews; repeated calls must supply cumulative prior work and each
review once. The caller accounts for elapsed time and external work. This tool
does not launch or cancel workers. At most the explicit retry limit can be
recommended. A caller must increment retry usage, recompute checks after repair
and enforce its own wall-clock/permission limits before any action.

Recommendations are `accept`, `reject`, `retry`, `abstain` or `escalate`.
Accept means only eligible for the bounded experiment. Hard failures reject;
missing evidence retries when repairable and within limits. Expired, mismatched,
self or conflicting reviews escalate (or abstain without escalation capacity).
Exhausted accounting limits abstain. Uncalibrated confidence scores never become
a risk probability or bypass a check. Versions, input digests, reasons, usage,
all reviews and adjudication parents accompany every decision. Human adjudication
requires an explicitly registered human adjudicator; original reviews remain.
No review can reverse a deterministic contradiction. The registry records caller
assertions of reviewer identity and independence; it cannot prove them.

`pareto(evaluations, objective)` retains feasible non-dominated vectors when
tradeoff weights are unresolved. No implicit weighted score selects a winner.
`audit(decisions, {seed, per_stratum})` draws uniformly without replacement in
each action stratum, including accepted cases. Linkage contains exact `n/N` and
the full frame digest. Give raters only `blinded_packet` joined to the indicated
traces with answerer identity masked, plus the frozen rubric; retain linkage
privately. `estimate(packet, bool_labels, stratum)` uses known inclusion
probabilities and refuses missing labels. It does not infer labels or estimate
population uncertainty without a declared sampling analysis.

The CLI accepts strict JSON, rejects duplicate keys/nonfinite values and writes
FND-01 payloads into a new directory. It reads no referenced files and executes
no task instructions. `schemas OUTPUT` exports the versioned domain schemas.
`evaluate INPUT OUTPUT` runs the fixture or an input of the same shape. Source
`--review-file FILE` appends separate review records while preserving originals;
duplicate review IDs fail. `audit BATCH OUTPUT --seed N --per-stratum N` exports
blinded assignments and separate linkage with inclusion probabilities.
Source
use requires Python 3.11+ and research-contracts. For a compatible existing
dependency directory, `scripts/run.py --dependency-site DIR MODULE ...` appends
it after the interpreter's standard library; it installs or alters nothing.

The study's weighted-score ablation deliberately bypasses public routing gates
inside `experiments/`; it is retained to measure objective misspecification and
is not an alternative library authorization policy.

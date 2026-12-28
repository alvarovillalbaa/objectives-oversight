# Registered audit integrity

The [opt-in successor](../../successors/registered-audit-v1/README.md) binds the
full declared decision frame and replays sampling/blinding before estimating
any stratum. It rejects truncated or altered packets and missing selected
labels. Exact integer fractions avoid float estimates outside the unit interval.
It does not authenticate decisions, infer labels, establish human review or
provide a population uncertainty analysis. The frozen 0.1 release is preserved.

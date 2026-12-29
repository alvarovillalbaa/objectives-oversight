# Objectives and oversight

<!-- project-family:start -->
> **Project family:** [Engineering Research](https://github.com/alvarovillalbaa#engineering-research) · **Area:** AI
<!-- project-family:end -->

Last updated: 2026-10-31

AI-04 is an offline objective evaluator, bounded review router and random audit
exporter. Hard constraints precede scores. Every recommendation binds the
objective, policy, trace and individual review versions. Recommendations grant
no runtime authority. Read the [supplied spec](docs/provenance/AI-04-objectives-oversight.md)
and [API contract](docs/references/api.md).

An opt-in [registered audit successor](successors/registered-audit-v1/README.md)
reconciles complete sampling frames/packets and emits exact stratum fractions.
The original source, frozen studies and deferred human-review status are preserved.

Use Python 3.11+, research-contracts 0.1.0 and its validator dependencies.
With research-contracts alongside this checkout and dependencies available:

```sh
export PYTHONPATH=src:../research-contracts/src
python3.12 -m objectives_oversight evaluate fixtures/example.json /tmp/ai04-example
python3.12 -m unittest discover -s tests/unit
python3.12 -m experiments.study replay
git diff --check
```

Outputs require a new directory. No provider, database, installation or external
write is needed. Study reviewers are explicitly scripted; human review and hosted
judge effects require actual reviewers and a separate measured budget. The
[release audit](docs/release.md) distinguishes software proof from research gates.
Human review is [explicitly deferred](docs/review-deferral.md) for this development
delivery; the packets remain unfilled and H2 is unmeasured.

[References](REFERENCES.md) · [Sources](SOURCES.md) · [Evidence limits](GAPS.md)

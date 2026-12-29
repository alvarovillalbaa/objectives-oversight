# Working in objectives-oversight

Implement AI-04 only. Read README.md and docs/provenance/AI-04-objectives-oversight.md.
FND-01 owns envelopes; this library only recommends bounded research actions.
It never grants permissions, runs tools, calls providers or controls equipment.
Preserve original outcomes, independent checks, disagreements and failed runs.
Synthetic reviewers are never human evidence. Unavailable arms stay visible.
Freeze protocol and computational inputs in Git before final outcome analysis.
Run `PYTHONPATH=src:../research-contracts/src python3.12 -m unittest discover -s tests/unit`
and `git diff --check`. Tests use T2 synthetic data, no service or database.
Respect Storage Guard. Do not install dependencies when its preflight fails.

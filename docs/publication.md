# Publication and evidence

Last updated: 2026-10-31

This personal AI-04 repository is private. GitHub repository creation used the
authenticated CLI because the connected GitHub tools expose PR/Git operations
but no repository-creation method. No CI, deployment, dependency installation,
provider or billing change was made. The local source history, exploratory
pilot, corrected pilot and final freeze remain intact.

Local `main` retains the first software commit. Remote `main` contains only a
repository-initialization README; the full implementation and evidence are in
[PR #1](https://github.com/alvarovillalbaa/objectives-oversight/pull/1) on
`ai04/offline-oversight`. The PR groups software, pilot, correction, protocol
freeze, full comparison and release evidence. It was initially held in draft
for human review. Alvaro has now [explicitly deferred that work](review-deferral.md),
allowing development integration while retaining the scientific limits. Actual
PR/merge state is tracked in release-status.json. No operational promotion is
claimed. The source export at revision 591bbfa passed 32 T2 tests, exact replay
of 1,440 pilot and 8,640 main scheduled rows, 63 FND-01 checks, independent
arithmetic/audit checks and both CLI flows with networking denied. Temporary
exports and CLI directories were removed. The original pilot is superseded,
retained for provenance and not additional independent evidence.

Fresh installation and hosted CI are unverified. Read-only existing validator
dependencies were used. The numerical policy still accepts false sources in
both ordinary and shifted fixtures; research and operational gates are distinct.

Ordinary Git push failed DNS. Direct subprocess networking was also unavailable;
authenticated GitHub API operations succeeded. The empty remote was initialized
with a README, then seven purpose-grouped local trees were published in order.
Each blob/tree identity was checked against Git. Remote commits have publication
timestamps and different IDs; [publication-map.json](publication-map.json)
preserves their exact correspondence to local computation history. Public
preregistration is not inferred from these later publication commits.

See [release audit](release.md), [source receipt](source-export.json),
[report](../reports/research.md) and [pending assignments](../review_adapters/README.md).

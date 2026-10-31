# Review-file adapters

Last updated: 2026-10-31

Human collection is **DEFERRED** by [Alvaro's explicit decision](../docs/review-deferral.md).
The existing `human-pending/` path retains the prepared packets and original
linkage; its status records the deferral. No assignments are completed.

The local CLI accepts review JSON conforming to `schemas/review.schema.json`.
Register reviewer type, exact version, declared independence and adjudication
authority in the governing policy first. Include objective/trace/policy digests,
rubric version, evidence and check coverage, actual review time and currency.
This is an authorized local import, not identity authentication. Source and
reviewer admission remain the caller's responsibility.

`human-pending/` contains two differently ordered **unfilled** assignment sets,
plus linkage that must be withheld from raters. Policy arm, router action, gold
label and answerer identity are masked. Task IDs revealing fault names are
replaced with opaque assignment IDs. Raters get observable traces, independent
synthetic world references and the frozen rubric. The process-versus-outcome
visibility intervention remains in each observed trace. No fields are filled in
by the implementation author. A future human study must measure training,
repeated review, audit and adjudication work; it must also run the fixed-human
reference arm, not infer reference quality from this sampled packet alone.

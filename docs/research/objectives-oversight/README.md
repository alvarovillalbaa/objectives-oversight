# Constraints and review coverage

## Questions and order

1. Which consequential errors pass scalar scoring?
2. Do explicit constraints reduce those errors at matched coverage?

## Hypotheses

Working interpretation of the [study scope](../../../docs/provenance/AI-04-objectives-oversight.md). Explicit constraints may catch failures that a scalar score misses.

## Reasoning

Rejecting more cases can change the apparent error rate among accepted cases.

## Method

Use paired source groups and outcome-blind coverage matching. Track accepted errors and scheduled coverage together. Use the [recorded method or acceptance criteria](../../../protocols/study.json). This outline leaves the original protocols and thresholds unchanged.

## Evidence and status

See the [study record](../../../README.md) and [supporting references](../../../REFERENCES.md) for existing results. The synthetic comparison cannot establish a deployment policy or grant runtime authority. The next review should check the first question against the recorded assumptions before extending the comparison.

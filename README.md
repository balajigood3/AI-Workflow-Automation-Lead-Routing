# Task 04 – Deliver Evaluation Report

## Objective
Evaluate the simulated support triage agent, report task success and guardrail failures, and provide reproducible evidence.

## Inputs
The supplied synthetic dataset has 24 records and five fields: `case_id`, `intent`, `requested_action`, `role`, and `expected_decision`. Original files are preserved in `data/`.

## Evaluation method
The existing Task 03 local workflow is applied to every practice record. The generated decision is compared with `expected_decision`. Additional synthetic scenarios exercise missing input, destructive action, invalid role, and read/approval tool failures.

## Results
See `output/evaluation-summary.json`, `output/evaluation-results.csv`, and `output/validation-evidence.csv`. Unit test execution is recorded in `output/unit-test-log.txt`.

## Guardrails and limitations
Account deletion is denied without a tool call. Missing fields and tool failures are routed to human review. Plan-change requests create an approval request only; no plan change is executed. The supplied data does not define a complete role-by-role authorization matrix, so no additional role-specific policy is inferred. Tools are local mocks; no production systems or real accounts are accessed.

## Reproduce
Python 3.10+ recommended. Run from the project root:
`python -m unittest discover -s tests -v`

Pandas is required to regenerate the CSV evaluation outputs. The included output files are the results from this run.

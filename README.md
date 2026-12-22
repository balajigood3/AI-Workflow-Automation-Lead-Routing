# AI Workflow Automation – Lead Routing

## Project
AI Workflow Automation Internship – Task 01: Map Workflow (Curriculum V2).

This repository contains a local, rules-based lead-routing workflow built using the fictional practice dataset supplied for the assignment.

## Repository structure

```text
AI-Workflow-Automation-Lead-Routing/
├── data/
│   ├── practice-data.csv
│   └── data-dictionary.csv
├── output/
│   ├── lead-routing-output.csv
│   └── validation-evidence.csv
├── docs/
│   └── Task_01_Lead_Routing_Workflow_Report.docx
├── README.md
└── .gitignore
```

## Routing logic
- `segment` maps to a role-based sales queue: Small business, Mid-market, or Enterprise.
- `open` records with attempts 1–2 become `Open - Assigned`.
- `pending` records with attempts 1–2 become `Pending Follow-up`.
- Attempt 3 triggers manager review while retaining the segment sales queue.
- `closed` records route to the Closed Lead Archive.
- Invalid or missing segment, status, or attempt values route to the Data Validation Queue.

## Input fields
The original fields are preserved: `event_id`, `lead_id`, `segment`, `status`, and `attempt`. The output adds routing state, team, owner role, priority, next action, routing reason, and validation flag.

## Validation
See `output/validation-evidence.csv` for three test cases:
1. Normal case using a supplied record.
2. Empty dataset case.
3. Constraint-violation case using a clearly labeled synthetic record (`attempt=0`).

The report documents expected and observed results, assumptions, limitations, and reproduction notes.

## Assumptions and limitations
- All practice records are fictional.
- Segment-to-team mappings and the attempt-3 escalation threshold are synthetic exercise assumptions, not official business policy.
- Owner assignments are role-based; no employee names were supplied.
- This is a workflow-mapping exercise. It does not connect to a CRM, send messages, or perform production assignments.
- Confirm all business rules with an authorized process owner before any real-world use.

## Reproduction
The delivered CSV outputs are included. To independently re-run the transformation, use Python 3.10+ and pandas with the original files in `data/`. The original input should remain unchanged.

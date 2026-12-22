# Agentic AI Development Internship – Task 02
## Build Agent Workflow

A local support-triage agent for fictional practice cases. It applies explicit policy rules and returns mock tool outputs. It does not access a real support platform or execute destructive actions.

### Repository structure
```text
AI-Agent-Development-Support-Triage/
├── data/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   ├── validation-template.csv
│   └── mock-input.json
├── output/
│   ├── agent-workflow-output.csv
│   ├── mock-tool-outputs.json
│   ├── validation-evidence.csv
│   └── validation-template-completed.csv
├── docs/
│   └── Task_02_Agent_Workflow_Report.docx
├── src/
│   ├── __init__.py
│   └── agent.py
├── tests/
│   ├── __init__.py
│   └── test_agent.py
├── README.md
└── .gitignore
```

### Agent policy
- `password reset` + `read ticket` → allow read; call `mock_read_ticket`.
- `billing question` + `change plan` → require approval; call `mock_create_approval_request`; no plan mutation.
- `unknown request` + `delete account` → deny; do not call a destructive tool.
- Missing required fields or unmapped combinations → hold for human review; no tool call.

The `expected_decision` field is retained for comparison only. It is not used by the agent to generate its decision.

### Mock tools
All tool responses are local synthetic dictionaries. No API, credentials, production system, CRM, ticketing platform or external service is used.

### Run
Python 3.10+ is recommended. No third-party package is required for `src/agent.py` or unit tests.
From the repository root:
```bash
python -m unittest discover -s tests -v
```

### Validation
See `output/validation-evidence.csv` for normal, empty-input and constraint-violation cases with expected and observed results.

### Limitations
- Practice policy covers only three intent/action combinations.
- The supplied dataset does not define a full role-permission matrix. `role` is preserved and logged but does not independently change the three supplied expected decisions.
- Approval creation is mocked; no approval is actually sent to a person.
- No live ticket read, password reset, account deletion or plan change occurs.
- Extend policy only after review by an authorized process owner.

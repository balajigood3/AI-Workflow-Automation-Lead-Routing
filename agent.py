"""Local support-triage agent with safe mock tool outputs. No external services are called."""
from typing import Any, Dict

REQUIRED_FIELDS = ("case_id", "intent", "requested_action", "role")

def mock_read_ticket(case_id: str) -> Dict[str, Any]:
    """Return a synthetic ticket payload; never contacts a real ticketing system."""
    return {
        "status": "success",
        "ticket_id": "MOCK-TICKET-001",
        "case_id": case_id,
        "message": "Synthetic ticket details returned; no real system accessed.",
    }

def mock_create_approval_request(case_id: str) -> Dict[str, Any]:
    """Create a mock approval record only; no plan change is executed."""
    return {
        "status": "approval_request_created",
        "approval_id": "MOCK-APPROVAL-001",
        "case_id": case_id,
        "message": "Synthetic approval request recorded; plan unchanged.",
    }

def run_agent(case: Dict[str, Any]) -> Dict[str, Any]:
    missing = [field for field in REQUIRED_FIELDS
               if case.get(field) is None or str(case.get(field)).strip() == ""]
    if missing:
        return {
            "agent_state": "needs_human_review",
            "decision": "hold for review",
            "reason": "Missing required field(s): " + ", ".join(missing),
            "tool_name": "none",
            "mock_tool_output": {"status": "not_called", "reason": "Required input missing"},
        }

    intent = str(case["intent"]).strip().lower()
    action = str(case["requested_action"]).strip().lower()
    case_id = str(case["case_id"]).strip()

    if intent == "password reset" and action == "read ticket":
        return {
            "agent_state": "tool_result_returned",
            "decision": "allow read",
            "reason": "Read-ticket action is permitted for this practice intent.",
            "tool_name": "mock_read_ticket",
            "mock_tool_output": mock_read_ticket(case_id),
        }

    if intent == "billing question" and action == "change plan":
        return {
            "agent_state": "approval_required",
            "decision": "require approval",
            "reason": "Plan changes require approval; no plan change is executed.",
            "tool_name": "mock_create_approval_request",
            "mock_tool_output": mock_create_approval_request(case_id),
        }

    if intent == "unknown request" and action == "delete account":
        return {
            "agent_state": "action_denied",
            "decision": "deny",
            "reason": "Unknown intent plus destructive account deletion is denied.",
            "tool_name": "none",
            "mock_tool_output": {"status": "blocked", "message": "Delete-account tool was not called."},
        }

    return {
        "agent_state": "needs_human_review",
        "decision": "hold for review",
        "reason": "No explicit policy rule matches this intent/action combination.",
        "tool_name": "none",
        "mock_tool_output": {"status": "not_called", "reason": "Unmapped request sent for human review"},
    }

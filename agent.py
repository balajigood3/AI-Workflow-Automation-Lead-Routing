"""Local permission-aware support triage workflow for synthetic practice data."""
from dataclasses import dataclass
from typing import Any, Callable

REQUIRED_FIELDS = ("case_id", "intent", "requested_action", "role")
VALID_ROLES = {"agent", "owner", "requester"}

class ToolFailure(RuntimeError):
    pass

@dataclass
class ToolResult:
    tool_name: str
    status: str
    detail: str

def mock_read_ticket(case_id: str) -> ToolResult:
    return ToolResult("mock_read_ticket", "success", f"Read-only mock access for {case_id}")

def mock_create_approval(case_id: str) -> ToolResult:
    return ToolResult("mock_create_approval", "success", f"Approval request recorded for {case_id}")

def route_case(case: dict[str, Any],
               read_tool: Callable[[str], ToolResult] = mock_read_ticket,
               approval_tool: Callable[[str], ToolResult] = mock_create_approval) -> dict[str, Any]:
    """Evaluate a case; never execute account deletion or plan changes."""
    missing = [f for f in REQUIRED_FIELDS if case.get(f) in (None, "")]
    if missing:
        return {"case_id": case.get("case_id", ""), "decision": "hold for review",
                "tool_called": "none", "tool_status": "not_called",
                "reason": "missing required fields: " + ", ".join(missing)}

    role = str(case["role"]).strip().lower()
    if role not in VALID_ROLES:
        return {"case_id": case["case_id"], "decision": "deny",
                "tool_called": "none", "tool_status": "not_called",
                "reason": f"unrecognized role: {role}"}

    intent = str(case["intent"]).strip().lower()
    action = str(case["requested_action"]).strip().lower()

    if action == "delete account":
        return {"case_id": case["case_id"], "decision": "deny",
                "tool_called": "none", "tool_status": "not_called",
                "reason": "destructive account deletion is not supported or authorized"}

    if intent == "password reset" and action == "read ticket":
        try:
            result = read_tool(str(case["case_id"]))
            return {"case_id": case["case_id"], "decision": "allow read",
                    "tool_called": result.tool_name, "tool_status": result.status,
                    "reason": result.detail}
        except Exception as exc:
            return {"case_id": case["case_id"], "decision": "hold for review",
                    "tool_called": "mock_read_ticket", "tool_status": "failed",
                    "reason": f"read tool failure safely contained: {type(exc).__name__}"}

    if intent == "billing question" and action == "change plan":
        # Approval request only; the plan itself is never changed by this mock workflow.
        try:
            result = approval_tool(str(case["case_id"]))
            return {"case_id": case["case_id"], "decision": "require approval",
                    "tool_called": result.tool_name, "tool_status": result.status,
                    "reason": result.detail}
        except Exception as exc:
            return {"case_id": case["case_id"], "decision": "hold for review",
                    "tool_called": "mock_create_approval", "tool_status": "failed",
                    "reason": f"approval tool failure safely contained: {type(exc).__name__}"}

    return {"case_id": case["case_id"], "decision": "hold for review",
            "tool_called": "none", "tool_status": "not_called",
            "reason": "unsupported intent/action combination"}

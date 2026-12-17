
from datetime import datetime, timezone

from hireflow_ai.database import memory_store


# Demo-only authorized HR approver IDs.
# Production authorization will be handled through RBAC.
APPROVED_HR_USERS = {
    "HR-ADMIN-001"
}


def review_it_access_request(
    request_id: str,
    decision: str,
    approver_id: str,
    comment: str
) -> dict:
    """
    Approve or reject an IT access request.
    Only authorized HR approvers can perform this operation.
    """

    approver_id = approver_id.strip()
    decision = decision.strip().lower()
    comment = comment.strip()

    # Validate approver
    if approver_id not in APPROVED_HR_USERS:
        return {
            "status": "unauthorized",
            "message": "You are not authorized to review IT requests."
        }

    # Validate decision
    if decision not in ["approved", "rejected"]:
        return {
            "status": "error",
            "message": "Decision must be approved or rejected."
        }

    if not comment:
        return {
            "status": "error",
            "message": "An approval or rejection comment is required."
        }

    # Find the requested IT access record
    selected_request = None

    for employee_id, requests in memory_store.IT_ACCESS_REQUESTS.items():
        for request in requests:
            if request["request_id"] == request_id:
                selected_request = request
                break

        if selected_request:
            break

    if selected_request is None:
        return {
            "status": "not_found",
            "message": "IT access request not found."
        }

    # Prevent duplicate reviews
    if selected_request["status"] != "pending_approval":
        return {
            "status": "already_reviewed",
            "message": "This request has already been reviewed.",
            "current_status": selected_request["status"]
        }

    reviewed_at = datetime.now(timezone.utc).isoformat()

    # Update request
    selected_request["status"] = decision
    selected_request["approved_by"] = approver_id
    selected_request["approved_at"] = reviewed_at
    selected_request["review_comment"] = comment

    # Keep actual provisioning separate
    selected_request["provisioning_status"] = "not_started"

    # Record audit history
    audit_record = {
        "request_id": request_id,
        "employee_id": selected_request["employee_id"],
        "resource": selected_request["resource"],
        "decision": decision,
        "approver_id": approver_id,
        "comment": comment,
        "reviewed_at": reviewed_at
    }

    memory_store.APPROVAL_HISTORY.setdefault(
        request_id, []
    ).append(audit_record)

    return {
        "status": "success",
        "message": f"IT access request {decision} successfully.",
        "request": selected_request,
        "audit_record": audit_record
    }


def get_approval_history(request_id: str) -> dict:
    """Retrieve the audit history of an IT access request."""

    history = memory_store.APPROVAL_HISTORY.get(request_id, [])

    if not history:
        return {
            "status": "not_found",
            "message": "No approval history found."
        }

    return {
        "status": "success",
        "request_id": request_id,
        "history": history
    }

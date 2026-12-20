
from datetime import datetime, timezone

from sqlalchemy import select, desc

from hireflow_ai.database.db import SessionLocal
from hireflow_ai.database.models import (
    ITAccessRequest,
    ApprovalHistory
)


# Demo-only authorized HR approver IDs.
# Production authorization will be implemented through RBAC.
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

    Saves the decision and audit history in PostgreSQL.
    Only authorized HR approvers can perform this operation.
    """

    if not all([
        request_id and request_id.strip(),
        decision and decision.strip(),
        approver_id and approver_id.strip(),
        comment and comment.strip()
    ]):
        return {
            "status": "error",
            "message": "All approval fields are required."
        }

    request_id = request_id.strip()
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

    db = SessionLocal()

    try:
        # Retrieve IT access request
        selected_request = db.scalar(
            select(ITAccessRequest)
            .where(ITAccessRequest.request_id == request_id)
            .with_for_update()
        )

        if selected_request is None:
            return {
                "status": "not_found",
                "message": "IT access request not found."
            }

        # Prevent duplicate reviews
        if selected_request.status != "pending_approval":
            return {
                "status": "already_reviewed",
                "message": "This request has already been reviewed.",
                "current_status": selected_request.status
            }

        reviewed_at = datetime.now(timezone.utc)

        # Update IT access request
        selected_request.status = decision
        selected_request.approved_by = approver_id
        selected_request.approved_at = reviewed_at
        selected_request.review_comment = comment

        # Approval does not provision actual access
        selected_request.provisioning_status = "not_started"

        # Create permanent audit history
        audit_record = ApprovalHistory(
            request_id=request_id,
            decision=decision,
            approver_id=approver_id,
            comment=comment,
            reviewed_at=reviewed_at
        )

        db.add(audit_record)

        # Save request update and audit history atomically
        db.commit()

        db.refresh(selected_request)
        db.refresh(audit_record)

        employee_name = selected_request.employee.employee_name

        request_data = {
            "request_id": selected_request.request_id,
            "employee_id": selected_request.employee_id,
            "employee_name": employee_name,
            "resource": selected_request.resource,
            "status": selected_request.status,
            "approved_by": selected_request.approved_by,
            "approved_at": selected_request.approved_at.isoformat(),
            "review_comment": selected_request.review_comment,
            "provisioning_status": selected_request.provisioning_status
        }

        audit_data = {
            "request_id": audit_record.request_id,
            "decision": audit_record.decision,
            "approver_id": audit_record.approver_id,
            "comment": audit_record.comment,
            "reviewed_at": audit_record.reviewed_at.isoformat()
        }

        return {
            "status": "success",
            "message": f"IT access request {decision} successfully.",
            "request": request_data,
            "audit_record": audit_data
        }

    except Exception as error:
        db.rollback()

        return {
            "status": "error",
            "message": f"IT access review failed: {str(error)}"
        }

    finally:
        db.close()


def get_approval_history(request_id: str) -> dict:
    """Retrieve IT access approval audit history from PostgreSQL."""

    if not request_id or not request_id.strip():
        return {
            "status": "error",
            "message": "Request ID is required."
        }

    request_id = request_id.strip()
    db = SessionLocal()

    try:
        # Confirm request exists
        access_request = db.get(ITAccessRequest, request_id)

        if access_request is None:
            return {
                "status": "not_found",
                "message": "IT access request not found."
            }

        # Retrieve audit history
        history_records = db.scalars(
            select(ApprovalHistory)
            .where(ApprovalHistory.request_id == request_id)
            .order_by(
                desc(ApprovalHistory.reviewed_at),
                desc(ApprovalHistory.id)
            )
        ).all()

        if not history_records:
            return {
                "status": "not_found",
                "message": "No approval history found."
            }

        history = [
            {
                "request_id": record.request_id,
                "decision": record.decision,
                "approver_id": record.approver_id,
                "comment": record.comment,
                "reviewed_at": record.reviewed_at.isoformat()
            }
            for record in history_records
        ]

        return {
            "status": "success",
            "request_id": request_id,
            "history": history
        }

    except Exception as error:
        return {
            "status": "error",
            "message": f"Approval history retrieval failed: {str(error)}"
        }

    finally:
        db.close()

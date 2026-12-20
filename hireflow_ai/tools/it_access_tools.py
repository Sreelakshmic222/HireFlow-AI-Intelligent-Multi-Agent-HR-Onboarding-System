
from uuid import uuid4

from sqlalchemy import select

from hireflow_ai.database.db import SessionLocal
from hireflow_ai.database.models import Employee, ITAccessRequest


def _serialize_request(request, employee_name):
    """Convert an IT access request into a dictionary."""

    return {
        "request_id": request.request_id,
        "employee_id": request.employee_id,
        "employee_name": employee_name,
        "resource": request.resource,
        "status": request.status,
        "requested_at": request.requested_at.isoformat(),
        "approved_by": request.approved_by,
        "approved_at": (
            request.approved_at.isoformat()
            if request.approved_at else None
        ),
        "review_comment": request.review_comment,
        "provisioning_status": request.provisioning_status
    }


def create_it_access_requests(employee_id: str) -> dict:
    """
    Create IT access requests based on employee job role.

    Requests are stored in PostgreSQL with pending_approval status.
    This function does not provision actual IT access.
    """

    if not employee_id or not employee_id.strip():
        return {
            "status": "error",
            "message": "Employee ID is required."
        }

    employee_id = employee_id.strip()
    db = SessionLocal()

    try:
        employee = db.get(Employee, employee_id)

        if employee is None:
            return {
                "status": "not_found",
                "message": "Employee record not found."
            }

        # Prevent duplicate request generation
        existing_requests = db.scalars(
            select(ITAccessRequest)
            .where(ITAccessRequest.employee_id == employee_id)
            .order_by(ITAccessRequest.requested_at)
        ).all()

        if existing_requests:
            requests = [
                _serialize_request(request, employee.employee_name)
                for request in existing_requests
            ]

            return {
                "status": "already_exists",
                "message": "IT access requests already exist.",
                "requests": requests
            }

        job_role = employee.job_role.lower()

        resources = [
            "Corporate email account",
            "Laptop configuration"
        ]

        if "python" in job_role or "developer" in job_role:
            resources.extend([
                "Development environment access",
                "Git repository access"
            ])

        if "data" in job_role or "analyst" in job_role:
            resources.extend([
                "Data analytics platform access",
                "Database read access"
            ])

        requests = []

        for resource in resources:
            request = ITAccessRequest(
                request_id=f"ITREQ-{uuid4().hex[:8].upper()}",
                employee_id=employee_id,
                resource=resource,
                status="pending_approval",
                provisioning_status="not_started"
            )

            db.add(request)
            requests.append(request)

        db.commit()

        for request in requests:
            db.refresh(request)

        request_records = [
            _serialize_request(request, employee.employee_name)
            for request in requests
        ]

        return {
            "status": "success",
            "employee_id": employee_id,
            "total_requests": len(request_records),
            "requests": request_records,
            "message": (
                "IT access requests created successfully. "
                "Human approval is required before provisioning."
            )
        }

    except Exception as error:
        db.rollback()

        return {
            "status": "error",
            "message": f"IT access request creation failed: {str(error)}"
        }

    finally:
        db.close()


def get_it_access_requests(employee_id: str) -> dict:
    """Retrieve IT access requests for an employee from PostgreSQL."""

    if not employee_id or not employee_id.strip():
        return {
            "status": "error",
            "message": "Employee ID is required."
        }

    employee_id = employee_id.strip()
    db = SessionLocal()

    try:
        employee = db.get(Employee, employee_id)

        if employee is None:
            return {
                "status": "not_found",
                "message": "Employee not found."
            }

        requests = db.scalars(
            select(ITAccessRequest)
            .where(ITAccessRequest.employee_id == employee_id)
            .order_by(ITAccessRequest.requested_at)
        ).all()

        if not requests:
            return {
                "status": "not_found",
                "message": "No IT access requests found."
            }

        request_records = [
            _serialize_request(request, employee.employee_name)
            for request in requests
        ]

        return {
            "status": "success",
            "employee_id": employee_id,
            "total_requests": len(request_records),
            "requests": request_records
        }

    except Exception as error:
        return {
            "status": "error",
            "message": f"IT access retrieval failed: {str(error)}"
        }

    finally:
        db.close()

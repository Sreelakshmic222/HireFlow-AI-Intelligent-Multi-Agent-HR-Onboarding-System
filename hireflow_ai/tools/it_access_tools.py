
from datetime import datetime, timezone
from uuid import uuid4

from hireflow_ai.database import memory_store


def create_it_access_requests(employee_id: str) -> dict:
    """
    Create IT access requests based on employee job role.

    Requests are created in pending_approval status.
    This function does not provision actual IT access.
    """

    employee = memory_store.EMPLOYEE_DATABASE.get(employee_id)

    if employee is None:
        return {
            "status": "not_found",
            "message": "Employee record not found."
        }

    # Prevent duplicate request generation
    if employee_id in memory_store.IT_ACCESS_REQUESTS:
        return {
            "status": "already_exists",
            "message": "IT access requests already exist.",
            "requests": memory_store.IT_ACCESS_REQUESTS[employee_id]
        }

    job_role = employee["job_role"].lower()

    # Common IT resources
    resources = [
        "Corporate email account",
        "Laptop configuration"
    ]

    # Role-specific resources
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
        request = {
            "request_id": f"ITREQ-{uuid4().hex[:8].upper()}",
            "employee_id": employee_id,
            "employee_name": employee["employee_name"],
            "resource": resource,
            "status": "pending_approval",
            "requested_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "approved_by": None,
            "approved_at": None,
            "provisioning_status": "not_started"
        }

        requests.append(request)

    memory_store.IT_ACCESS_REQUESTS[employee_id] = requests

    return {
        "status": "success",
        "employee_id": employee_id,
        "total_requests": len(requests),
        "requests": requests,
        "message": (
            "IT access requests created successfully. "
            "Human approval is required before provisioning."
        )
    }


def get_it_access_requests(employee_id: str) -> dict:
    """Retrieve IT access requests for an employee."""

    requests = memory_store.IT_ACCESS_REQUESTS.get(employee_id)

    if requests is None:
        return {
            "status": "not_found",
            "message": "No IT access requests found."
        }

    return {
        "status": "success",
        "employee_id": employee_id,
        "total_requests": len(requests),
        "requests": requests
    }

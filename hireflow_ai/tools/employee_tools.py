
from datetime import datetime
from hireflow_ai.database import memory_store
from hireflow_ai.tools.onboarding_tools import (
    create_onboarding_checklist
)


def register_employee(
    employee_name: str,
    email: str,
    job_role: str,
    start_date: str
) -> dict:
    """
    Register a new employee and generate onboarding tasks.

    Registration creates a record pending HR review.
    It does not approve onboarding or grant IT access.
    """

    # Validate required fields
    if not all([
        employee_name.strip(),
        email.strip(),
        job_role.strip(),
        start_date.strip()
    ]):
        return {
            "status": "error",
            "message": "All employee fields are required."
        }

    # Validate date format
    try:
        datetime.strptime(start_date, "%Y-%m-%d")
    except ValueError:
        return {
            "status": "error",
            "message": "Start date must use YYYY-MM-DD format."
        }

    # Basic email validation
    email = email.strip().lower()

    if "@" not in email or "." not in email.split("@")[-1]:
        return {
            "status": "error",
            "message": "Please provide a valid email address."
        }

    # Prevent duplicate employee registration
    for employee in memory_store.EMPLOYEE_DATABASE.values():
        if employee["email"].lower() == email:
            return {
                "status": "duplicate",
                "message": "An employee with this email already exists."
            }

    # Generate unique employee ID
    employee_id = (
        f"EMP-{memory_store.NEXT_EMPLOYEE_NUMBER}"
    )

    memory_store.NEXT_EMPLOYEE_NUMBER += 1

    # Generate onboarding checklist
    checklist = create_onboarding_checklist(
        employee_name=employee_name.strip(),
        job_role=job_role.strip(),
        start_date=start_date
    )

    # Create employee record
    employee_record = {
        "employee_id": employee_id,
        "employee_name": employee_name.strip(),
        "email": email,
        "job_role": job_role.strip(),
        "start_date": start_date,
        "onboarding_status": "pending_hr_review"
    }

    # Save employee and tasks
    memory_store.EMPLOYEE_DATABASE[employee_id] = (
        employee_record
    )

    memory_store.TASK_DATABASE[employee_id] = (
        checklist["tasks"]
    )

    return {
        "status": "success",
        "message": "Employee registered successfully. HR review is pending.",
        "employee": employee_record,
        "generated_tasks": checklist["tasks"]
    }


def get_employee_details(employee_id: str) -> dict:
    """Retrieve employee information."""

    employee = memory_store.EMPLOYEE_DATABASE.get(
        employee_id
    )

    if employee is None:
        return {
            "status": "not_found",
            "message": "Employee not found."
        }

    return {
        "status": "success",
        "employee": employee
    }

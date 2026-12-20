
from datetime import datetime

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from hireflow_ai.database.db import SessionLocal
from hireflow_ai.database.models import Employee, OnboardingTask
from hireflow_ai.tools.onboarding_tools import create_onboarding_checklist


def _generate_employee_id(db):
    """
    Generate the next employee ID.
    Preserve existing prototype numbering starting at EMP-1002.
    """

    employee_ids = db.scalars(
        select(Employee.employee_id)
    ).all()

    numbers = []

    for employee_id in employee_ids:
        try:
            numbers.append(int(employee_id.split("-")[1]))
        except (IndexError, ValueError):
            continue

    # Start at EMP-1002 when the PostgreSQL database is empty.
    next_number = max(numbers, default=1001) + 1

    return f"EMP-{next_number}"


def register_employee(
    employee_name: str,
    email: str,
    job_role: str,
    start_date: str
) -> dict:
    """
    Register a new employee in PostgreSQL
    and automatically generate onboarding tasks.
    """

    # Validate required fields
    if not all([
        employee_name and employee_name.strip(),
        email and email.strip(),
        job_role and job_role.strip(),
        start_date and start_date.strip()
    ]):
        return {
            "status": "error",
            "message": "All employee fields are required."
        }

    employee_name = employee_name.strip()
    email = email.strip().lower()
    job_role = job_role.strip()

    # Validate date format
    try:
        parsed_start_date = datetime.strptime(
            start_date.strip(),
            "%Y-%m-%d"
        ).date()

    except ValueError:
        return {
            "status": "error",
            "message": "Start date must use YYYY-MM-DD format."
        }

    # Validate email
    if "@" not in email or "." not in email.split("@")[-1]:
        return {
            "status": "error",
            "message": "Please provide a valid email address."
        }

    db = SessionLocal()

    try:
        # Check duplicate email
        existing_employee = db.scalar(
            select(Employee).where(Employee.email == email)
        )

        if existing_employee:
            return {
                "status": "duplicate",
                "message": "An employee with this email already exists."
            }

        # Generate unique employee ID
        employee_id = _generate_employee_id(db)

        # Generate onboarding checklist
        checklist = create_onboarding_checklist(
            employee_name=employee_name,
            job_role=job_role,
            start_date=parsed_start_date.isoformat()
        )

        # Create employee record
        employee = Employee(
            employee_id=employee_id,
            employee_name=employee_name,
            email=email,
            job_role=job_role,
            start_date=parsed_start_date,
            onboarding_status="pending_hr_review"
        )

        db.add(employee)

        # Save onboarding tasks
        for task in checklist["tasks"]:
            onboarding_task = OnboardingTask(
                task_id=task["task_id"],
                employee_id=employee_id,
                task_name=task["task_name"],
                status=task["status"]
            )

            db.add(onboarding_task)

        # Save employee and tasks in one transaction
        db.commit()
        db.refresh(employee)

        employee_record = {
            "employee_id": employee.employee_id,
            "employee_name": employee.employee_name,
            "email": employee.email,
            "job_role": employee.job_role,
            "start_date": employee.start_date.isoformat(),
            "onboarding_status": employee.onboarding_status
        }

        generated_tasks = checklist["tasks"]

        return {
            "status": "success",
            "message": "Employee registered successfully. HR review is pending.",
            "employee": employee_record,
            "generated_tasks": generated_tasks
        }

    except IntegrityError:
        db.rollback()

        return {
            "status": "duplicate",
            "message": "An employee with this email or ID already exists."
        }

    except Exception as error:
        db.rollback()

        return {
            "status": "error",
            "message": f"Employee registration failed: {str(error)}"
        }

    finally:
        db.close()


def get_employee_details(employee_id: str) -> dict:
    """
    Retrieve employee information from PostgreSQL.
    """

    db = SessionLocal()

    try:
        employee = db.get(Employee, employee_id.strip())

        if employee is None:
            return {
                "status": "not_found",
                "message": "Employee not found."
            }

        employee_record = {
            "employee_id": employee.employee_id,
            "employee_name": employee.employee_name,
            "email": employee.email,
            "job_role": employee.job_role,
            "start_date": employee.start_date.isoformat(),
            "onboarding_status": employee.onboarding_status
        }

        return {
            "status": "success",
            "employee": employee_record
        }

    except Exception as error:
        return {
            "status": "error",
            "message": f"Employee retrieval failed: {str(error)}"
        }

    finally:
        db.close()


from sqlalchemy import select

from hireflow_ai.database.db import SessionLocal
from hireflow_ai.database.models import Employee, OnboardingTask


def get_onboarding_tasks(employee_id: str) -> dict:
    """Retrieve onboarding tasks for an employee from PostgreSQL."""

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

        tasks = db.scalars(
            select(OnboardingTask)
            .where(OnboardingTask.employee_id == employee_id)
            .order_by(OnboardingTask.id)
        ).all()

        task_records = [
            {
                "task_id": task.task_id,
                "task_name": task.task_name,
                "status": task.status
            }
            for task in tasks
        ]

        return {
            "status": "success",
            "employee_id": employee_id,
            "tasks": task_records
        }

    except Exception as error:
        return {
            "status": "error",
            "message": f"Task retrieval failed: {str(error)}"
        }

    finally:
        db.close()


def update_task_status(
    employee_id: str,
    task_id: str,
    status: str
) -> dict:
    """Update an onboarding task status in PostgreSQL."""

    allowed_statuses = [
        "pending",
        "in_progress",
        "completed"
    ]

    if status not in allowed_statuses:
        return {
            "status": "error",
            "message": "Invalid task status."
        }

    if not employee_id or not employee_id.strip():
        return {
            "status": "error",
            "message": "Employee ID is required."
        }

    if not task_id or not task_id.strip():
        return {
            "status": "error",
            "message": "Task ID is required."
        }

    employee_id = employee_id.strip()
    task_id = task_id.strip()

    db = SessionLocal()

    try:
        employee = db.get(Employee, employee_id)

        if employee is None:
            return {
                "status": "not_found",
                "message": "Employee not found."
            }

        task = db.scalar(
            select(OnboardingTask).where(
                OnboardingTask.employee_id == employee_id,
                OnboardingTask.task_id == task_id
            )
        )

        if task is None:
            return {
                "status": "not_found",
                "message": "Task not found."
            }

        task.status = status

        db.commit()
        db.refresh(task)

        updated_task = {
            "task_id": task.task_id,
            "task_name": task.task_name,
            "status": task.status
        }

        return {
            "status": "success",
            "updated_task": updated_task
        }

    except Exception as error:
        db.rollback()

        return {
            "status": "error",
            "message": f"Task update failed: {str(error)}"
        }

    finally:
        db.close()

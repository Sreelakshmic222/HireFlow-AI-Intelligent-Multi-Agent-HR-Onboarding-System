
TASK_DATABASE = {
    "EMP-1001": [
        {
            "task_id": "TASK-001",
            "task_name": "Submit education certificate",
            "status": "completed"
        },
        {
            "task_id": "TASK-002",
            "task_name": "Complete HR orientation",
            "status": "pending"
        },
        {
            "task_id": "TASK-003",
            "task_name": "Configure laptop",
            "status": "in_progress"
        }
    ]
}


def get_onboarding_tasks(employee_id: str) -> dict:
    """Retrieve onboarding tasks for an employee."""

    tasks = TASK_DATABASE.get(employee_id)

    if tasks is None:
        return {
            "status": "not_found",
            "message": "No onboarding records found."
        }

    return {
        "status": "success",
        "employee_id": employee_id,
        "tasks": tasks
    }


def update_task_status(
    employee_id: str,
    task_id: str,
    status: str
) -> dict:
    """Update an onboarding task status."""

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

    tasks = TASK_DATABASE.get(employee_id)

    if tasks is None:
        return {
            "status": "not_found",
            "message": "Employee not found."
        }

    for task in tasks:
        if task["task_id"] == task_id:
            task["status"] = status

            return {
                "status": "success",
                "updated_task": task
            }

    return {
        "status": "not_found",
        "message": "Task not found."
    }

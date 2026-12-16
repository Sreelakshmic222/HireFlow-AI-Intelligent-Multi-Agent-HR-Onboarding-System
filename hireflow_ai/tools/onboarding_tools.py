
def create_onboarding_checklist(
    employee_name: str,
    job_role: str,
    start_date: str
) -> dict:
    """
    Generate a draft onboarding checklist for a new employee.

    Args:
        employee_name: Employee's full name.
        job_role: Employee's designation.
        start_date: Employee's joining date.
    """

    tasks = [
        "Complete employee information form",
        "Submit education documents",
        "Submit identity documents",
        "Complete HR orientation",
        "Review company HR policies",
        "Meet reporting manager",
        "Complete IT onboarding"
    ]

    role = job_role.lower()

    if "python" in role or "developer" in role:
        tasks.extend([
            "Request development environment access",
            "Request Git repository access",
            "Set up development tools"
        ])

    checklist = []

    for index, task in enumerate(tasks, start=1):
        checklist.append({
            "task_id": f"TASK-{index:03d}",
            "task_name": task,
            "status": "pending"
        })

    return {
        "status": "draft_created",
        "employee_name": employee_name,
        "job_role": job_role,
        "start_date": start_date,
        "tasks": checklist,
        "message": "Draft checklist generated. HR approval required."
    }

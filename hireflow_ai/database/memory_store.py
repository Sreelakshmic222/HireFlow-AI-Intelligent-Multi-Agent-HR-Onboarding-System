
# Temporary in-memory storage for HireFlow AI.
# We will migrate this to PostgreSQL in Phase 5.

EMPLOYEE_DATABASE = {}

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

NEXT_EMPLOYEE_NUMBER = 1002
EMAIL_DRAFTS = {}
# IT access requests
IT_ACCESS_REQUESTS = {}

# Approval audit history
APPROVAL_HISTORY = {}

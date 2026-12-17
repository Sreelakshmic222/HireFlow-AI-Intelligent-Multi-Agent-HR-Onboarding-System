
from datetime import datetime

from hireflow_ai.database import memory_store


def generate_welcome_email(employee_id: str) -> dict:
    """
    Generate and save a welcome email draft for a registered employee.

    The email is saved for HR review and is never sent automatically.
    """

    # Retrieve employee information
    employee = memory_store.EMPLOYEE_DATABASE.get(employee_id)

    if employee is None:
        return {
            "status": "not_found",
            "message": "Employee record not found."
        }

    employee_name = employee["employee_name"]
    email = employee["email"]
    job_role = employee["job_role"]
    start_date = employee["start_date"]

    # Format joining date
    try:
        formatted_date = datetime.strptime(
            start_date, "%Y-%m-%d"
        ).strftime("%B %d, %Y")
    except ValueError:
        return {
            "status": "error",
            "message": "Invalid employee joining date."
        }

    # Generate email subject
    subject = f"Welcome to the Team, {employee_name}!"

    # Generate personalized email body
    body = f"""
Dear {employee_name},

Welcome aboard!

We are delighted to have you join our organization
as a {job_role}.

Your joining date is {formatted_date}.

Your onboarding checklist has been created.
Our HR team will guide you through the remaining
joining formalities and help you get started.

We look forward to working with you!

Best regards,
HR Team
"""

    # Create draft ID
    draft_id = f"EMAIL-{len(memory_store.EMAIL_DRAFTS) + 1:04d}"

    # Save email draft
    email_draft = {
        "draft_id": draft_id,
        "employee_id": employee_id,
        "recipient": email,
        "subject": subject,
        "body": body.strip(),
        "status": "pending_hr_review"
    }

    memory_store.EMAIL_DRAFTS[employee_id] = email_draft

    return {
        "status": "success",
        "message": "Welcome email draft generated successfully. HR review is required before sending.",
        "email_draft": email_draft
    }


def get_welcome_email_draft(employee_id: str) -> dict:
    """Retrieve a previously generated welcome email draft."""

    draft = memory_store.EMAIL_DRAFTS.get(employee_id)

    if draft is None:
        return {
            "status": "not_found",
            "message": "No welcome email draft found for this employee."
        }

    return {
        "status": "success",
        "email_draft": draft
    }

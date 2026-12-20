
from sqlalchemy import select, desc

from hireflow_ai.database.db import SessionLocal
from hireflow_ai.database.models import Employee, EmailDraft


def _generate_draft_id(db):
    """Generate the next email draft ID."""

    existing_ids = db.scalars(
        select(EmailDraft.draft_id)
    ).all()

    numbers = []

    for draft_id in existing_ids:
        try:
            numbers.append(int(draft_id.split("-")[1]))
        except (IndexError, ValueError):
            continue

    next_number = max(numbers, default=0) + 1

    return f"EMAIL-{next_number:04d}"


def generate_welcome_email(employee_id: str) -> dict:
    """
    Generate and save a welcome email draft for a registered employee.

    The email is saved in PostgreSQL for HR review.
    It is never sent automatically.
    """

    if not employee_id or not employee_id.strip():
        return {
            "status": "error",
            "message": "Employee ID is required."
        }

    employee_id = employee_id.strip()
    db = SessionLocal()

    try:
        # Retrieve employee from PostgreSQL
        employee = db.get(Employee, employee_id)

        if employee is None:
            return {
                "status": "not_found",
                "message": "Employee record not found."
            }

        employee_name = employee.employee_name
        email = employee.email
        job_role = employee.job_role

        # Employee.start_date is a Python date object
        formatted_date = employee.start_date.strftime("%B %d, %Y")

        subject = f"Welcome to the Team, {employee_name}!"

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
""".strip()

        draft_id = _generate_draft_id(db)

        # Create PostgreSQL email draft
        email_draft = EmailDraft(
            draft_id=draft_id,
            employee_id=employee_id,
            recipient=email,
            subject=subject,
            body=body,
            status="pending_hr_review"
        )

        db.add(email_draft)
        db.commit()
        db.refresh(email_draft)

        draft_record = {
            "draft_id": email_draft.draft_id,
            "employee_id": email_draft.employee_id,
            "recipient": email_draft.recipient,
            "subject": email_draft.subject,
            "body": email_draft.body,
            "status": email_draft.status
        }

        return {
            "status": "success",
            "message": (
                "Welcome email draft generated successfully. "
                "HR review is required before sending."
            ),
            "email_draft": draft_record
        }

    except Exception as error:
        db.rollback()

        return {
            "status": "error",
            "message": f"Email draft generation failed: {str(error)}"
        }

    finally:
        db.close()


def get_welcome_email_draft(employee_id: str) -> dict:
    """Retrieve the latest welcome email draft from PostgreSQL."""

    if not employee_id or not employee_id.strip():
        return {
            "status": "error",
            "message": "Employee ID is required."
        }

    employee_id = employee_id.strip()
    db = SessionLocal()

    try:
        # Confirm employee exists
        employee = db.get(Employee, employee_id)

        if employee is None:
            return {
                "status": "not_found",
                "message": "Employee not found."
            }

        # Retrieve latest draft for this employee
        draft = db.scalar(
            select(EmailDraft)
            .where(EmailDraft.employee_id == employee_id)
            .order_by(
                desc(EmailDraft.created_at),
                desc(EmailDraft.draft_id)
            )
            .limit(1)
        )

        if draft is None:
            return {
                "status": "not_found",
                "message": (
                    "No welcome email draft found for this employee."
                )
            }

        draft_record = {
            "draft_id": draft.draft_id,
            "employee_id": draft.employee_id,
            "recipient": draft.recipient,
            "subject": draft.subject,
            "body": draft.body,
            "status": draft.status
        }

        return {
            "status": "success",
            "email_draft": draft_record
        }

    except Exception as error:
        return {
            "status": "error",
            "message": f"Email draft retrieval failed: {str(error)}"
        }

    finally:
        db.close()

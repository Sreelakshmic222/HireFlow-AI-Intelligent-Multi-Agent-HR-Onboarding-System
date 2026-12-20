
from fastapi import APIRouter, HTTPException

from hireflow_ai.tools.email_tools import (
    generate_welcome_email,
    get_welcome_email_draft,
)

router = APIRouter(
    prefix="/api/emails",
    tags=["Welcome Emails"],
)


@router.post("/{employee_id}")
def create_welcome_email(employee_id: str):
    """Generate a welcome email draft for an employee."""

    result = generate_welcome_email(employee_id)

    if result.get("status") == "not_found":
        raise HTTPException(
            status_code=404,
            detail=result,
        )

    if result.get("status") != "success":
        raise HTTPException(
            status_code=400,
            detail=result,
        )

    return result


@router.get("/{employee_id}")
def retrieve_welcome_email(employee_id: str):
    """Retrieve the latest welcome email draft."""

    result = get_welcome_email_draft(employee_id)

    if result.get("status") == "not_found":
        raise HTTPException(
            status_code=404,
            detail=result,
        )

    if result.get("status") != "success":
        raise HTTPException(
            status_code=500,
            detail=result,
        )

    return result

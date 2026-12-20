
from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from hireflow_ai.tools.task_tools import (
    get_onboarding_tasks,
    update_task_status,
)

router = APIRouter(
    prefix="/api/tasks",
    tags=["Onboarding Tasks"],
)


class TaskStatusUpdate(BaseModel):
    status: Literal["pending", "in_progress", "completed"]


@router.get("/{employee_id}")
def retrieve_tasks(employee_id: str):
    """Retrieve all onboarding tasks for an employee."""

    result = get_onboarding_tasks(employee_id)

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


@router.patch("/{employee_id}/{task_id}")
def change_task_status(
    employee_id: str,
    task_id: str,
    request: TaskStatusUpdate,
):
    """Update the status of an employee onboarding task."""

    result = update_task_status(
        employee_id=employee_id,
        task_id=task_id,
        status=request.status,
    )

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

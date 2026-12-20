
from fastapi import APIRouter, HTTPException

from hireflow_ai.tools.it_access_tools import (
    create_it_access_requests,
    get_it_access_requests,
)
from hireflow_ai.tools.approval_tools import get_approval_history

router = APIRouter(
    prefix="/api/it-access",
    tags=["IT Access Management"],
)


@router.post("/{employee_id}")
def create_access_requests(employee_id: str):
    """Create IT access requests for an employee."""

    result = create_it_access_requests(employee_id)

    if result.get("status") == "not_found":
        raise HTTPException(status_code=404, detail=result)

    if result.get("status") not in {"success", "already_exists"}:
        raise HTTPException(status_code=400, detail=result)

    return result


@router.get("/{employee_id}")
def retrieve_access_requests(employee_id: str):
    """Retrieve all IT access requests for an employee."""

    result = get_it_access_requests(employee_id)

    if result.get("status") == "not_found":
        raise HTTPException(status_code=404, detail=result)

    if result.get("status") != "success":
        raise HTTPException(status_code=500, detail=result)

    return result


@router.get("/history/{request_id}")
def retrieve_approval_history(request_id: str):
    """Retrieve the approval history for an IT request."""

    result = get_approval_history(request_id)

    if result.get("status") == "not_found":
        raise HTTPException(status_code=404, detail=result)

    if result.get("status") != "success":
        raise HTTPException(status_code=500, detail=result)

    return result

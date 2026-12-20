
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

from hireflow_ai.tools.approval_tools import (
    review_it_access_request,
    get_approval_history,
)

router = APIRouter(
    prefix="/api/approvals",
    tags=["HR Approvals"],
)


class ApprovalReview(BaseModel):
    decision: Literal["approved", "rejected"]
    approver_id: str = Field(min_length=1, max_length=50)
    comment: str = Field(min_length=5, max_length=1000)


@router.post("/{request_id}")
def review_request(
    request_id: str,
    review: ApprovalReview,
):
    """Review an IT access request as an authorized HR administrator."""

    result = review_it_access_request(
        request_id=request_id,
        decision=review.decision,
        approver_id=review.approver_id,
        comment=review.comment,
    )

    if result.get("status") == "not_found":
        raise HTTPException(status_code=404, detail=result)

    if result.get("status") == "unauthorized":
        raise HTTPException(status_code=403, detail=result)

    if result.get("status") != "success":
        raise HTTPException(status_code=400, detail=result)

    return result


@router.get("/{request_id}/history")
def approval_history(request_id: str):
    """Retrieve the review audit history of an IT access request."""

    result = get_approval_history(request_id)

    if result.get("status") == "not_found":
        raise HTTPException(status_code=404, detail=result)

    if result.get("status") != "success":
        raise HTTPException(status_code=500, detail=result)

    return result

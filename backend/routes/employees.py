
from datetime import date

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.dependencies import get_db
from hireflow_ai.database.models import Employee
from hireflow_ai.tools.employee_tools import (
    register_employee,
    get_employee_details,
)

router = APIRouter(
    prefix="/api/employees",
    tags=["Employees"],
)


class EmployeeCreate(BaseModel):
    employee_name: str = Field(min_length=2, max_length=100)
    email: str = Field(min_length=5, max_length=150)
    job_role: str = Field(min_length=2, max_length=100)
    start_date: date


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_employee(employee: EmployeeCreate):
    """Register a new employee and generate onboarding tasks."""

    result = register_employee(
        employee_name=employee.employee_name,
        email=employee.email,
        job_role=employee.job_role,
        start_date=employee.start_date.isoformat(),
    )

    if result.get("status") != "success":
        error_status = result.get("status")

        if error_status in {"already_exists", "duplicate_email"}:
            raise HTTPException(
                status_code=409,
                detail=result,
            )

        raise HTTPException(
            status_code=400,
            detail=result,
        )

    return result


@router.get("/{employee_id}")
def retrieve_employee(employee_id: str):
    """Retrieve employee details by employee ID."""

    result = get_employee_details(employee_id)

    if result.get("status") == "not_found":
        raise HTTPException(
            status_code=404,
            detail="Employee not found.",
        )

    if result.get("status") != "success":
        raise HTTPException(
            status_code=500,
            detail=result,
        )

    return result


@router.get("/")
def list_employees(db: Session = Depends(get_db)):
    """Retrieve all registered employees."""

    employees = db.scalars(
        select(Employee).order_by(Employee.created_at.desc())
    ).all()

    return {
        "status": "success",
        "total_employees": len(employees),
        "employees": [
            {
                "employee_id": employee.employee_id,
                "employee_name": employee.employee_name,
                "email": employee.email,
                "job_role": employee.job_role,
                "start_date": employee.start_date.isoformat(),
                "onboarding_status": employee.onboarding_status,
                "created_at": (
                    employee.created_at.isoformat()
                    if employee.created_at else None
                ),
            }
            for employee in employees
        ],
    }

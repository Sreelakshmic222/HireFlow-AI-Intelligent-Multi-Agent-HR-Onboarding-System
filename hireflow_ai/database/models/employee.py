
from datetime import date, datetime

from sqlalchemy import Date, DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from hireflow_ai.database.db import Base


class Employee(Base):
    __tablename__ = "employees"

    employee_id: Mapped[str] = mapped_column(String(20), primary_key=True)
    employee_name: Mapped[str] = mapped_column(String(150), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    job_role: Mapped[str] = mapped_column(String(100), nullable=False)
    start_date: Mapped[date] = mapped_column(Date, nullable=False)
    onboarding_status: Mapped[str] = mapped_column(
        String(50), default="pending_hr_review", nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    tasks: Mapped[list["OnboardingTask"]] = relationship(
        back_populates="employee", cascade="all, delete-orphan"
    )
    email_drafts: Mapped[list["EmailDraft"]] = relationship(
        back_populates="employee", cascade="all, delete-orphan"
    )
    it_access_requests: Mapped[list["ITAccessRequest"]] = relationship(
        back_populates="employee", cascade="all, delete-orphan"
    )


from datetime import datetime

from sqlalchemy import (
    DateTime, ForeignKey, Integer, String,
    UniqueConstraint, func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from hireflow_ai.database.db import Base


class OnboardingTask(Base):
    __tablename__ = "onboarding_tasks"

    __table_args__ = (
        UniqueConstraint(
            "employee_id", "task_id",
            name="uq_employee_task"
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    task_id: Mapped[str] = mapped_column(String(30), nullable=False)
    employee_id: Mapped[str] = mapped_column(
        ForeignKey("employees.employee_id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    task_name: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[str] = mapped_column(
        String(30), default="pending", nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    employee: Mapped["Employee"] = relationship(back_populates="tasks")

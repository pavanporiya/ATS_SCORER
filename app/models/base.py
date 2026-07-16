"""
SQLAlchemy declarative base and common mixins.

All ORM models should inherit from Base and optionally use TimestampMixin.

Example:
    from app.models.base import Base, TimestampMixin

    class Resume(TimestampMixin, Base):
        __tablename__ = "resumes"
        id = mapped_column(Integer, primary_key=True)
        ...
"""

from datetime import datetime

from sqlalchemy import func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Declarative base for all ORM models."""

    pass


class TimestampMixin:
    """Mixin that adds created_at and updated_at columns."""

    created_at: Mapped[datetime] = mapped_column(
        server_default=func.now(),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

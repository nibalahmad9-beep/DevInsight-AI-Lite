from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    ForeignKey,
    CheckConstraint,
    UniqueConstraint
)

from sqlalchemy.orm import relationship

from .database import Base


def current_time():
    return datetime.now(timezone.utc)


# 1. Users Table
class User(Base):

    __tablename__ = "users"

    user_id = Column(
        Integer,
        primary_key=True
    )

    full_name = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(150),
        unique=True,
        nullable=False
    )

    password_hash = Column(
        String(255),
        nullable=True
    )

    role = Column(
        String(30),
        default="Reporter",
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=current_time
    )

    issues = relationship(
        "Issue",
        back_populates="user"
    )


# 2. Categories Table
class Category(Base):

    __tablename__ = "categories"

    category_id = Column(
        Integer,
        primary_key=True
    )

    category_name = Column(
        String(100),
        unique=True,
        nullable=False
    )

    description = Column(
        String(500)
    )

    issues = relationship(
        "Issue",
        back_populates="category"
    )


# 3. Issues Table
class Issue(Base):

    __tablename__ = "issues"

    issue_id = Column(
        Integer,
        primary_key=True
    )

    title = Column(
        String(150),
        nullable=False
    )

    description = Column(
        String(2000),
        nullable=False
    )

    priority = Column(
        String(20),
        nullable=False
    )

    status = Column(
        String(20),
        default="Open",
        nullable=False
    )

    user_id = Column(
        Integer,
        ForeignKey("users.user_id"),
        nullable=False
    )

    category_id = Column(
        Integer,
        ForeignKey("categories.category_id"),
        nullable=True
    )

    created_at = Column(
        DateTime,
        default=current_time
    )

    updated_at = Column(
        DateTime,
        default=current_time,
        onupdate=current_time
    )

    user = relationship(
        "User",
        back_populates="issues"
    )

    category = relationship(
        "Category",
        back_populates="issues"
    )

    __table_args__ = (
        CheckConstraint(
            "priority IN ('High', 'Medium', 'Low')"
        ),
        CheckConstraint(
            "status IN ('Open', 'Closed')"
        ),
        CheckConstraint(
            "length(trim(title)) BETWEEN 1 AND 150"
        ),
    )


# 4. Duplicate Suggestions Table
class DuplicateSuggestion(Base):

    __tablename__ = "duplicate_suggestions"

    suggestion_id = Column(
        Integer,
        primary_key=True
    )

    source_issue_id = Column(
        Integer,
        ForeignKey(
            "issues.issue_id",
            ondelete="CASCADE"
        ),
        nullable=False
    )

    candidate_issue_id = Column(
        Integer,
        ForeignKey(
            "issues.issue_id",
            ondelete="CASCADE"
        ),
        nullable=False
    )

    similarity_score = Column(
        Float,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=current_time
    )

    __table_args__ = (
        CheckConstraint(
            "similarity_score BETWEEN 0 AND 1"
        ),
        CheckConstraint(
            "source_issue_id != candidate_issue_id"
        ),
        UniqueConstraint(
            "source_issue_id",
            "candidate_issue_id"
        ),
    )
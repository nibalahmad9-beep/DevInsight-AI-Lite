from datetime import datetime

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


# Common validation rules
class IssueBase(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    title: str = Field(
        min_length=1,
        max_length=150
    )

    description: str = Field(
        min_length=1,
        max_length=2000
    )

    priority: Literal[
        "High",
        "Medium",
        "Low"
    ]


# Create Issue
class IssueCreate(IssueBase):
    pass


# Update Issue
class IssueUpdate(IssueBase):

    status: Literal[
        "Open",
        "Closed"
    ]


# Issue Response
class IssueResponse(IssueBase):

    issue_id: int

    status: str

    user_id: int

    category_id: int | None

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
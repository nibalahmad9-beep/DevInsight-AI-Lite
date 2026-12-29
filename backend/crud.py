from sqlalchemy.orm import Session

from . import models
from . import schemas


# Create a new issue
def create_issue(
    db: Session,
    issue: schemas.IssueCreate,
    user_id: int
):

    new_issue = models.Issue(
        title=issue.title,
        description=issue.description,
        priority=issue.priority,
        status="Open",
        user_id=user_id
    )

    db.add(new_issue)

    db.commit()

    db.refresh(new_issue)

    return new_issue


# Get all issues
def get_issues(db: Session):

    return (
        db.query(models.Issue)
        .order_by(models.Issue.issue_id)
        .all()
    )


# Get issue by ID
def get_issue(
    db: Session,
    issue_id: int
):

    return db.get(
        models.Issue,
        issue_id
    )


# Update an existing issue
def update_issue(
    db: Session,
    issue_id: int,
    issue: schemas.IssueUpdate
):

    existing_issue = get_issue(
        db,
        issue_id
    )

    if existing_issue is None:
        return None

    existing_issue.title = issue.title

    existing_issue.description = issue.description

    existing_issue.priority = issue.priority

    existing_issue.status = issue.status

    db.commit()

    db.refresh(existing_issue)

    return existing_issue


# Delete an issue
def delete_issue(
    db: Session,
    issue_id: int
):

    existing_issue = get_issue(
        db,
        issue_id
    )

    if existing_issue is None:
        return False

    db.delete(existing_issue)

    db.commit()

    return True
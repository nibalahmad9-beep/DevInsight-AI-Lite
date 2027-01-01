from fastapi import (
    Request,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from .database import get_db
from .auth import get_current_user
from .models import Issue


# =====================================
# Authentication
# =====================================

def require_user(
    request: Request,
    user=Depends(get_current_user)
):

    if user is None:

        if request.url.path.startswith("/dashboard"):

            raise HTTPException(
                status_code=303,
                headers={"Location": "/login"}
            )

        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    request.state.user = user

    return user


# =====================================
# Administrator Permission
# =====================================

def require_admin(
    user=Depends(require_user)
):

    if user.role != "Administrator":

        raise HTTPException(
            status_code=403,
            detail="Administrator access required"
        )

    return user


# =====================================
# Issue Ownership
# =====================================

def require_issue_owner(
    issue_id: int,
    user=Depends(require_user),
    db: Session = Depends(get_db)
):

    issue = db.get(Issue, issue_id)

    if issue is None:

        raise HTTPException(
            status_code=404,
            detail="Issue not found"
        )

    if (
        issue.user_id != user.user_id
        and user.role != "Administrator"
    ):

        raise HTTPException(
            status_code=403,
            detail="You cannot edit this issue"
        )

    return issue
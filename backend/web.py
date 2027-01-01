from pathlib import Path

from fastapi import APIRouter, Request, Depends, Form

from fastapi.responses import RedirectResponse

from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session

from sqlalchemy.exc import SQLAlchemyError

from pydantic import ValidationError

from .database import get_db

from . import crud, schemas


# Create Web Router
router = APIRouter()


# Templates Directory
BASE_DIR = Path(__file__).resolve().parent

templates = Jinja2Templates(
    directory=str(BASE_DIR / "templates")
)


# Success Messages
MESSAGES = {
    "created": "Issue created successfully.",
    "updated": "Issue updated successfully.",
    "deleted": "Issue deleted successfully."
}


# Error Messages
ERRORS = {
    "missing": "Issue not found.",
    "database": "Database operation failed. Please try again."
}


# Dashboard Page
@router.get("/dashboard")
def dashboard(
    request: Request,
    search: str = "",
    priority: str = "",
    status: str = "",
    message: str = "",
    error: str = "",
    db: Session = Depends(get_db)
):

    # Get all issues from database
    all_issues = crud.get_issues(db)

    # Dashboard statistics
    total = len(all_issues)

    open_count = sum(
        1 for issue in all_issues
        if issue.status == "Open"
    )

    closed_count = sum(
        1 for issue in all_issues
        if issue.status == "Closed"
    )

    high_count = sum(
        1 for issue in all_issues
        if issue.priority == "High"
    )

    issues = all_issues

    # Search by title
    if search.strip():

        issues = [
            issue for issue in issues
            if search.strip().lower() in issue.title.lower()
        ]

    # Filter by priority
    if priority:

        issues = [
            issue for issue in issues
            if issue.priority == priority
        ]

    # Filter by status
    if status:

        issues = [
            issue for issue in issues
            if issue.status == status
        ]

    # Sort by priority
    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    issues = sorted(
        issues,
        key=lambda issue: priority_order.get(
            issue.priority, 4
        )
    )

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "issues": issues,
            "total": total,
            "open_count": open_count,
            "closed_count": closed_count,
            "high_count": high_count,
            "search": search,
            "priority": priority,
            "status": status,
            "message": MESSAGES.get(message),
            "error": ERRORS.get(error)
        }
    )


# Display Create Issue Page
@router.get("/dashboard/create")
def create_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="create.html",
        context={
            "form": {
                "title": "",
                "description": "",
                "priority": "Medium"
            }
        }
    )


# Save New Issue
@router.post("/dashboard/create")
def create_issue(
    request: Request,
    title: str = Form(""),
    description: str = Form(""),
    priority: str = Form(""),
    db: Session = Depends(get_db)
):

    form = {
        "title": title,
        "description": description,
        "priority": priority
    }

    try:

        issue_data = schemas.IssueCreate(**form)

        crud.create_issue(
            db,
            issue_data,
            request.app.state.demo_user_id
        )

        return RedirectResponse(
            url="/dashboard?message=created",
            status_code=303
        )

    except ValidationError:

        return templates.TemplateResponse(
            request=request,
            name="create.html",
            context={
                "form": form,
                "error": (
                    "Please enter a valid title, "
                    "description and priority."
                )
            },
            status_code=422
        )

    except SQLAlchemyError:

        db.rollback()

        return templates.TemplateResponse(
            request=request,
            name="create.html",
            context={
                "form": form,
                "error": "Unable to save the issue."
            },
            status_code=500
        )


# Display Issue Details
@router.get("/dashboard/{issue_id}")
def issue_details(
    request: Request,
    issue_id: int,
    db: Session = Depends(get_db)
):

    issue = crud.get_issue(db, issue_id)

    if issue is None:

        return RedirectResponse(
            url="/dashboard?error=missing",
            status_code=303
        )

    return templates.TemplateResponse(
        request=request,
        name="details.html",
        context={
            "issue": issue
        }
    )


# Display Edit Page
@router.get("/dashboard/{issue_id}/edit")
def edit_page(
    request: Request,
    issue_id: int,
    db: Session = Depends(get_db)
):

    issue = crud.get_issue(db, issue_id)

    if issue is None:

        return RedirectResponse(
            url="/dashboard?error=missing",
            status_code=303
        )

    return templates.TemplateResponse(
        request=request,
        name="edit.html",
        context={
            "issue": issue,
            "form": issue
        }
    )


# Update Issue
@router.post("/dashboard/{issue_id}/edit")
def update_issue(
    request: Request,
    issue_id: int,
    title: str = Form(""),
    description: str = Form(""),
    priority: str = Form(""),
    status: str = Form(""),
    db: Session = Depends(get_db)
):

    issue = crud.get_issue(db, issue_id)

    if issue is None:

        return RedirectResponse(
            url="/dashboard?error=missing",
            status_code=303
        )

    form = {
        "title": title,
        "description": description,
        "priority": priority,
        "status": status
    }

    try:

        issue_data = schemas.IssueUpdate(**form)

        updated_issue = crud.update_issue(
            db,
            issue_id,
            issue_data
        )

        if updated_issue is None:

            return RedirectResponse(
                url="/dashboard?error=missing",
                status_code=303
            )

        return RedirectResponse(
            url="/dashboard?message=updated",
            status_code=303
        )

    except ValidationError:

        return templates.TemplateResponse(
            request=request,
            name="edit.html",
            context={
                "issue": issue,
                "form": form,
                "error": "Please enter valid issue information."
            },
            status_code=422
        )

    except SQLAlchemyError:

        db.rollback()

        return RedirectResponse(
            url="/dashboard?error=database",
            status_code=303
        )


# Delete Issue
@router.post("/dashboard/{issue_id}/delete")
def delete_issue(
    issue_id: int,
    db: Session = Depends(get_db)
):

    try:

        deleted = crud.delete_issue(db, issue_id)

        if not deleted:

            return RedirectResponse(
                url="/dashboard?error=missing",
                status_code=303
            )

        return RedirectResponse(
            url="/dashboard?message=deleted",
            status_code=303
        )

    except SQLAlchemyError:

        db.rollback()

        return RedirectResponse(
            url="/dashboard?error=database",
            status_code=303
        )
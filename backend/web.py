from pathlib import Path

from fastapi import APIRouter, Request, Depends, Form

from fastapi.responses import RedirectResponse

from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session

from sqlalchemy.exc import SQLAlchemyError

from pydantic import ValidationError

from .database import get_db

from . import crud, schemas

from .ai_service import predict_category

from .similarity import find_duplicates

from .models import Category, DuplicateSuggestion

from .auth import get_current_user

from .permissions import (
    require_user,
    require_admin,
    require_issue_owner
)

from fastapi import HTTPException
# Create Web Router
router = APIRouter(
    dependencies=[Depends(require_user)]
)


# Templates Directory
BASE_DIR = Path(__file__).resolve().parent

templates = Jinja2Templates(
    directory=str(BASE_DIR / "templates")
)


# Success Messages
MESSAGES = {
    "created": "Issue created successfully.",
    "updated": "Issue updated successfully.",
    "deleted": "Issue deleted successfully.",

    "duplicate": (
        "Issue saved successfully. "
        "AI detected a possible duplicate issue."
    )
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
# Save New Issue
@router.post("/dashboard/create")
def create_issue(
    request: Request,
    title: str = Form(""),
    description: str = Form(""),
    priority: str = Form(""),
    db: Session = Depends(get_db)
):

    user = get_current_user(request, db)

    if user is None:

        return RedirectResponse(
            url="/login",
            status_code=303
        )

    form = {
        "title": title,
        "description": description,
        "priority": priority
    }

    try:

        issue_data = schemas.IssueCreate(**form)

        # Get existing issues
        existing_issues = crud.get_issues(db)

        # AI Classification
        text = (
            issue_data.title + " " +
            issue_data.description
        )

        try:

            prediction = predict_category(text)

            category_name = prediction["category"]

        except Exception:

            category_name = None

        # Duplicate Detection
        duplicates = find_duplicates(
            issue_data.title,
            issue_data.description,
            existing_issues
        )

        # Find or create category
        category = None

        if category_name:

            category = (
                db.query(Category)
                .filter(
                    Category.category_name == category_name
                )
                .first()
            )

            if category is None:

                category = Category(
                    category_name=category_name,
                    description="AI generated category"
                )

                db.add(category)
                db.flush()

        # Create issue
        from .models import Issue

        new_issue = Issue(
            title=issue_data.title,
            description=issue_data.description,
            priority=issue_data.priority,
            status="Open",
            user_id=user.user_id,
            category_id=(
                category.category_id
                if category else None
            )
        )

        db.add(new_issue)

        db.flush()

        # Save duplicate suggestions
        for item in duplicates:

            suggestion = DuplicateSuggestion(
                source_issue_id=new_issue.issue_id,
                candidate_issue_id=item["issue_id"],
                similarity_score=item["similarity_score"]
            )

            db.add(suggestion)

        db.commit()

        if duplicates:

            return RedirectResponse(
                url="/dashboard?message=duplicate",
                status_code=303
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
                "error": "Please enter valid issue information."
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

    # Get similar issues
    suggestions = (
        db.query(DuplicateSuggestion)
        .filter(
            (DuplicateSuggestion.source_issue_id == issue_id)
            |
            (DuplicateSuggestion.candidate_issue_id == issue_id)
        )
        .order_by(
            DuplicateSuggestion.similarity_score.desc()
        )
        .all()
    )

    duplicates = []

    seen_ids = set()

    for suggestion in suggestions:

        if suggestion.source_issue_id == issue_id:

            similar_id = suggestion.candidate_issue_id

        else:

            similar_id = suggestion.source_issue_id

        if similar_id in seen_ids:
            continue

        similar_issue = crud.get_issue(
            db,
            similar_id
        )

        if similar_issue:

            seen_ids.add(similar_id)

            duplicates.append({

                "issue_id": similar_issue.issue_id,

                "title": similar_issue.title,

                "similarity": round(
                    suggestion.similarity_score * 100,
                    2
                )
            })

    return templates.TemplateResponse(
        request=request,
        name="details.html",
        context={
            "issue": issue,
            "duplicates": duplicates
        }
    )
# Display Edit Page
@router.get(
    "/dashboard/{issue_id}/edit",
    dependencies=[Depends(require_issue_owner)]
)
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
@router.post(
    "/dashboard/{issue_id}/edit",
    dependencies=[Depends(require_issue_owner)]
)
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
        if (
            request.state.user.role != "Administrator"
            and issue_data.status != issue.status
        ):

            raise HTTPException(
                status_code=403,
                detail="Only administrators can change status"
            )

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
@router.post(
    "/dashboard/{issue_id}/delete",
    dependencies=[Depends(require_admin)]
)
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
from contextlib import asynccontextmanager

from fastapi import (
    FastAPI,
    Depends,
    HTTPException,
    Path
)

from fastapi.responses import JSONResponse

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from . import models
from . import schemas
from . import crud

from .database import (
    engine,
    Base,
    SessionLocal,
    get_db
)


# Initialize database
@asynccontextmanager
async def lifespan(app: FastAPI):

    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:

        demo_user = (
            db.query(models.User)
            .filter(
                models.User.email == "reporter@example.com"
            )
            .first()
        )

        if demo_user is None:

            demo_user = models.User(
                full_name="Demo Reporter",
                email="reporter@example.com",
                role="Reporter"
            )

            db.add(demo_user)
            db.commit()
            db.refresh(demo_user)

        app.state.demo_user_id = demo_user.user_id

    yield


# Create FastAPI application
app = FastAPI(
    title="DevInsight AI Lite",
    description="Issue Management Backend and Database",
    version="1.0.0",
    lifespan=lifespan
)


# Handle database errors
@app.exception_handler(SQLAlchemyError)
async def database_error_handler(request, exc):

    return JSONResponse(
        status_code=500,
        content={
            "detail": "Database operation failed."
        }
    )


# Home endpoint
@app.get("/")
def home():

    return {
        "message": "Welcome to DevInsight AI Lite",
        "status": "Running"
    }


# Health check
@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


# 1. Create Issue
@app.post(
    "/issues",
    response_model=schemas.IssueResponse,
    status_code=201
)
def create_issue(
    issue: schemas.IssueCreate,
    db: Session = Depends(get_db)
):

    return crud.create_issue(
        db,
        issue,
        app.state.demo_user_id
    )


# 2. Get All Issues
@app.get(
    "/issues",
    response_model=list[schemas.IssueResponse]
)
def get_all_issues(
    db: Session = Depends(get_db)
):

    return crud.get_issues(db)


# 3. Get Issue By ID
@app.get(
    "/issues/{issue_id}",
    response_model=schemas.IssueResponse
)
def get_issue(
    issue_id: int = Path(gt=0),
    db: Session = Depends(get_db)
):

    issue = crud.get_issue(
        db,
        issue_id
    )

    if issue is None:

        raise HTTPException(
            status_code=404,
            detail="Issue not found"
        )

    return issue


# 4. Update Issue
@app.put(
    "/issues/{issue_id}",
    response_model=schemas.IssueResponse
)
def update_issue(
    issue: schemas.IssueUpdate,
    issue_id: int = Path(gt=0),
    db: Session = Depends(get_db)
):

    updated_issue = crud.update_issue(
        db,
        issue_id,
        issue
    )

    if updated_issue is None:

        raise HTTPException(
            status_code=404,
            detail="Issue not found"
        )

    return updated_issue


# 5. Delete Issue
@app.delete("/issues/{issue_id}")
def delete_issue(
    issue_id: int = Path(gt=0),
    db: Session = Depends(get_db)
):

    deleted = crud.delete_issue(
        db,
        issue_id
    )

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Issue not found"
        )

    return {
        "message": "Issue deleted successfully"
    }
# =====================================
# Week 4 - Web Application
# =====================================

from pathlib import Path as FilePath

from fastapi.staticfiles import StaticFiles

from .web import router as web_router


# Static Files Directory
WEB_DIR = FilePath(__file__).resolve().parent

app.mount(
    "/static",
    StaticFiles(directory=str(WEB_DIR / "static")),
    name="static"
)


# Connect Web Pages
app.include_router(web_router)
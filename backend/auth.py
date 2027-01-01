from pathlib import Path

from fastapi import (
    APIRouter,
    Request,
    Depends,
    Form
)

from fastapi.responses import RedirectResponse

from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session

from sqlalchemy.exc import IntegrityError

from email_validator import validate_email, EmailNotValidError

from .database import get_db

from .models import User

from .security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token,
    ACCESS_TOKEN_EXPIRE_MINUTES
)


# Create authentication router
router = APIRouter()

BASE_DIR = Path(__file__).resolve().parent

templates = Jinja2Templates(
    directory=str(BASE_DIR / "templates")
)


# =====================================
# Get Current User
# =====================================

def get_current_user(
    request: Request,
    db: Session = Depends(get_db)
):

    token = request.cookies.get("access_token")

    if not token:
        return None

    user_id = decode_access_token(token)

    if user_id is None:
        return None

    return db.get(User, user_id)


# =====================================
# Register Page
# =====================================

@router.get("/register")
def register_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="register.html",
        context={}
    )


# =====================================
# Create New Account
# =====================================

@router.post("/register")
def register(
    request: Request,
    full_name: str = Form(""),
    email: str = Form(""),
    password: str = Form(""),
    confirm_password: str = Form(""),
    db: Session = Depends(get_db)
):

    full_name = full_name.strip()

    email = email.strip().lower()

    def show_error(message):

        return templates.TemplateResponse(
            request=request,
            name="register.html",
            context={
                "error": message,
                "full_name": full_name,
                "email": email
            },
            status_code=422
        )

    # Validate name
    if not 2 <= len(full_name) <= 100:

        return show_error(
            "Please enter a valid full name."
        )

    # Validate email
    try:

        email = validate_email(
            email,
            check_deliverability=False
        ).normalized.lower()

    except EmailNotValidError:

        return show_error(
            "Please enter a valid email address."
        )

    if len(email) > 150:

        return show_error(
            "Email address is too long."
        )

    # Validate password
    if not 8 <= len(password) <= 128:

        return show_error(
            "Password must contain 8 to 128 characters."
        )

    if password != confirm_password:

        return show_error(
            "Passwords do not match."
        )

    # Check existing account
    existing_user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if existing_user:

        return show_error(
            "Email already registered."
        )

    # Create account
    new_user = User(
        full_name=full_name,
        email=email,
        password_hash=hash_password(password),
        role="Reporter"
    )

    try:

        db.add(new_user)

        db.commit()

    except IntegrityError:

        db.rollback()

        return show_error(
            "Unable to create account."
        )

    return RedirectResponse(
        url="/login?registered=true",
        status_code=303
    )


# =====================================
# Login Page
# =====================================

@router.get("/login")
def login_page(
    request: Request,
    registered: bool = False
):

    message = None

    if registered:

        message = "Account created successfully. Please login."

    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={
            "message": message
        }
    )


# =====================================
# User Login
# =====================================

@router.post("/login")
def login(
    request: Request,
    email: str = Form(""),
    password: str = Form(""),
    db: Session = Depends(get_db)
):

    email = email.strip().lower()

    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if (
        not user
        or not user.password_hash
        or not verify_password(
            password,
            user.password_hash
        )
    ):

        return templates.TemplateResponse(
            request=request,
            name="login.html",
            context={
                "error": "Invalid email or password.",
                "email": email
            },
            status_code=401
        )

    # Generate JWT token
    token = create_access_token(user.user_id)

    response = RedirectResponse(
        url="/dashboard",
        status_code=303
    )

    # Store access token
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        samesite="lax",
        secure=request.url.scheme == "https",
        max_age=ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )

    return response


# =====================================
# Logout
# =====================================

@router.post("/logout")
def logout():

    response = RedirectResponse(
        url="/login",
        status_code=303
    )

    response.delete_cookie("access_token")

    return response
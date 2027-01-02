import os
import secrets
import tempfile

from pathlib import Path

import pytest


# Create isolated test environment
test_directory = tempfile.TemporaryDirectory()

test_database = (
    Path(test_directory.name) / "test.db"
)

os.environ["DATABASE_URL"] = (
    f"sqlite:///{test_database.as_posix()}"
)

os.environ["SECRET_KEY"] = secrets.token_hex(32)


from fastapi.testclient import TestClient

from backend.main import app

from backend.database import Base, engine, SessionLocal

from backend.models import User


# Verify test database isolation
if (
    engine.url.get_backend_name() != "sqlite"
    or Path(engine.url.database).resolve()
    != test_database.resolve()
):

    raise RuntimeError(
        "Test database isolation failed."
    )


# Create test client
@pytest.fixture
def client():

    Base.metadata.create_all(bind=engine)

    try:

        with TestClient(app) as test_client:

            yield test_client

    finally:

        Base.metadata.drop_all(bind=engine)

        engine.dispose()


# Test user information
@pytest.fixture
def user_data():

    return {
        "full_name": "Test User",
        "email": "testuser@example.com",
        "password": "TestPassword123!",
        "confirm_password": "TestPassword123!"
    }


# Authenticated Reporter
@pytest.fixture
def logged_client(client, user_data):

    response = client.post(
        "/register",
        data=user_data,
        follow_redirects=False
    )

    assert response.status_code == 303

    response = client.post(
        "/login",
        data={
            "email": user_data["email"],
            "password": user_data["password"]
        },
        follow_redirects=False
    )

    assert response.status_code == 303

    return client


# Authenticated Administrator
@pytest.fixture
def admin_client(logged_client, user_data):

    with SessionLocal() as db:

        user = (
            db.query(User)
            .filter(User.email == user_data["email"])
            .one()
        )

        user.role = "Administrator"

        db.commit()

    return logged_client


# Sample issue
@pytest.fixture
def issue_data():

    return {
        "title": "Database Error",
        "description": "Database connection failed",
        "priority": "High"
    }
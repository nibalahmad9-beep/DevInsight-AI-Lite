from backend.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token
)


# =====================================
# 1. Test Registration
# =====================================

def test_registration(client, user_data):

    response = client.post(
        "/register",
        data=user_data,
        follow_redirects=False
    )

    assert response.status_code == 303


# =====================================
# 2. Test Duplicate Email
# =====================================

def test_duplicate_email(client, user_data):

    client.post(
        "/register",
        data=user_data,
        follow_redirects=False
    )

    response = client.post(
        "/register",
        data=user_data,
        follow_redirects=False
    )

    assert response.status_code == 422


# =====================================
# 3. Test Successful Login
# =====================================

def test_login(logged_client):

    assert "access_token" in logged_client.cookies

    response = logged_client.get("/issues")

    assert response.status_code == 200


# =====================================
# 4. Test Incorrect Password
# =====================================

def test_wrong_password(client, user_data):

    client.post(
        "/register",
        data=user_data,
        follow_redirects=False
    )

    response = client.post(
        "/login",
        data={
            "email": user_data["email"],
            "password": "WrongPassword123"
        },
        follow_redirects=False
    )

    assert response.status_code == 401


# =====================================
# 5. Test Unauthorized Access
# =====================================

def test_unauthorized_access(client):

    response = client.get("/issues")

    assert response.status_code == 401


# =====================================
# 6. Test Forbidden Delete
# =====================================

def test_forbidden_delete(logged_client, issue_data):

    created = logged_client.post(
        "/issues",
        json=issue_data
    )

    issue_id = created.json()["issue_id"]

    response = logged_client.delete(
        f"/issues/{issue_id}"
    )

    assert response.status_code == 403


# =====================================
# 7. Test Logout
# =====================================

def test_logout(logged_client):

    response = logged_client.post(
        "/logout",
        follow_redirects=False
    )

    assert response.status_code == 303

    assert "access_token" not in logged_client.cookies

    response = logged_client.get("/issues")

    assert response.status_code == 401


# =====================================
# 8. Test Password Hashing
# =====================================

def test_password_hashing():

    password = "TestPassword123!"

    hashed = hash_password(password)

    assert hashed != password

    assert verify_password(password, hashed) is True

    assert verify_password("WrongPassword", hashed) is False


# =====================================
# 9. Test JWT Token
# =====================================

def test_jwt_token():

    token = create_access_token(1)

    user_id = decode_access_token(token)

    assert user_id == 1


# =====================================
# 10. Test Invalid Token
# =====================================

def test_invalid_token():

    result = decode_access_token("invalid-token")

    assert result is None


# =====================================
# 11. Test Reporter Status Permissions
# =====================================

def test_reporter_status_change(
    logged_client,
    issue_data
):

    created = logged_client.post(
        "/issues",
        json=issue_data
    )

    issue_id = created.json()["issue_id"]

    updated_data = {
        **issue_data,
        "status": "Closed"
    }

    response = logged_client.put(
        f"/issues/{issue_id}",
        json=updated_data
    )

    assert response.status_code == 403
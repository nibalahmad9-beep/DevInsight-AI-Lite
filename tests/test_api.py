# =====================================
# 1. Test Home Page
# =====================================

def test_home(client):

    response = client.get("/")

    assert response.status_code == 200


# =====================================
# 2. Test Health Check
# =====================================

def test_health(client):

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"


# =====================================
# 3. Test Create Issue
# =====================================

def test_create_issue(logged_client, issue_data):

    response = logged_client.post(
        "/issues",
        json=issue_data
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Database Error"

    assert data["priority"] == "High"

    assert data["status"] == "Open"


# =====================================
# 4. Test Get All Issues
# =====================================

def test_get_all_issues(logged_client, issue_data):

    logged_client.post(
        "/issues",
        json=issue_data
    )

    response = logged_client.get("/issues")

    assert response.status_code == 200

    assert len(response.json()) == 1


# =====================================
# 5. Test Get Issue By ID
# =====================================

def test_get_issue_by_id(logged_client, issue_data):

    created = logged_client.post(
        "/issues",
        json=issue_data
    )

    issue_id = created.json()["issue_id"]

    response = logged_client.get(
        f"/issues/{issue_id}"
    )

    assert response.status_code == 200

    assert response.json()["issue_id"] == issue_id


# =====================================
# 6. Test Update Issue
# =====================================

def test_update_issue(admin_client, issue_data):

    created = admin_client.post(
        "/issues",
        json=issue_data
    )

    issue_id = created.json()["issue_id"]

    updated_data = {
        "title": "Database Error",
        "description": "Problem resolved",
        "priority": "Low",
        "status": "Closed"
    }

    response = admin_client.put(
        f"/issues/{issue_id}",
        json=updated_data
    )

    assert response.status_code == 200

    assert response.json()["status"] == "Closed"

    assert response.json()["priority"] == "Low"


# =====================================
# 7. Test Delete Issue
# =====================================

def test_delete_issue(admin_client, issue_data):

    created = admin_client.post(
        "/issues",
        json=issue_data
    )

    issue_id = created.json()["issue_id"]

    response = admin_client.delete(
        f"/issues/{issue_id}"
    )

    assert response.status_code == 200

    check = admin_client.get(
        f"/issues/{issue_id}"
    )

    assert check.status_code == 404


# =====================================
# 8. Test Invalid Input
# =====================================

def test_invalid_input(logged_client):

    invalid_data = {
        "title": "",
        "description": "Invalid issue",
        "priority": "Urgent"
    }

    response = logged_client.post(
        "/issues",
        json=invalid_data
    )

    assert response.status_code == 422


# =====================================
# 9. Test Missing Issue
# =====================================

def test_missing_issue(logged_client):

    response = logged_client.get(
        "/issues/99999"
    )

    assert response.status_code == 404
# Week 3 - Backend and Database

## DevInsight AI Lite

### Student Information

- Name: Nibal Ahmad Saleh Jaber
- Student ID: 202310540
- Major: Software Engineering
- University: Jadara University

## 1. Introduction

This week focuses on developing the backend
and database of the DevInsight AI Lite system.

The application provides REST API endpoints
to create, retrieve, update and delete issues.

## 2. Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn
- Swagger UI

## 3. Database Tables

| Table | Description |
|---|---|
| Users | Stores user information |
| Issues | Stores software issues |
| Categories | Stores issue categories |
| Duplicate Suggestions | Stores similar issue relationships |

## 4. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home page |
| GET | /health | Health check |
| POST | /issues | Create an issue |
| GET | /issues | Retrieve all issues |
| GET | /issues/{issue_id} | Retrieve a specific issue |
| PUT | /issues/{issue_id} | Update an issue |
| DELETE | /issues/{issue_id} | Delete an issue |

## 5. Create Issue

### Endpoint

POST /issues

### Request Example

```json
{
  "title": "Login Error",
  "description": "User cannot login with valid credentials",
  "priority": "High"
}
```

### Example Response

```json
{
  "title": "Login Error",
  "description": "User cannot login with valid credentials",
  "priority": "High",
  "issue_id": 2,
  "status": "Open",
  "user_id": 1,
  "category_id": null,
  "created_at": "2026-12-29T13:06:20.442934",
  "updated_at": "2026-12-29T13:06:20.443196"
}
```

Status Code: 201 Created

## 6. Update Issue

### Endpoint

PUT /issues/1

### Request Example

```json
{
  "title": "Login Error",
  "description": "Login problem has been resolved",
  "priority": "Low",
  "status": "Closed"
}
```

Expected Status Code: 200 OK

## 7. Delete Issue

### Endpoint

DELETE /issues/2

### Expected Response

```json
{
  "message": "Issue deleted successfully"
}
```

Expected Status Code: 200 OK

## 8. Input Validation

The application validates incoming data
using Pydantic.

### Invalid Input Example

```json
{
  "title": "",
  "description": "Testing invalid input",
  "priority": "Urgent"
}
```

Expected Status Code: 422 Unprocessable Entity

## 9. Missing Record

GET /issues/2 after deletion.

### Expected Response

```json
{
  "detail": "Issue not found"
}
```

Expected Status Code: 404 Not Found

## 10. Testing Summary

| Test | Expected Result |
|---|---|
| Create issue | 201 Created |
| Retrieve issues | 200 OK |
| Retrieve existing issue | 200 OK |
| Update issue | 200 OK |
| Delete issue | 200 OK |
| Invalid input | 422 Validation Error |
| Missing issue | 404 Not Found |
| Restart application | Saved records remain available |

## 11. Database Persistence

SQLite provides persistent storage.

To verify persistence, create an issue,
restart the server and retrieve the same issue
using its ID. Compare its saved fields before
and after restarting the application.

## 12. Installation

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

The database tables are created automatically
when the application starts.

## 13. Running the Application

```bash
python -m uvicorn backend.main:app --reload
```

## 14. API Documentation

Open Swagger UI using the following URL:

http://127.0.0.1:8000/docs

## 15. Current Limitations

The application currently uses a demonstration
user for local testing.

Authentication, authorization and machine
learning integration are planned for later weeks.
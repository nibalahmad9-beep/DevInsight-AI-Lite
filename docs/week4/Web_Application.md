# Week 4 - Full-Stack Web Application

## DevInsight AI Lite

### Student Information

- Name: Nibal Ahmad Saleh Jaber
- Major: Software Engineering
- University: Jadara University

## 1. Introduction

This week focuses on developing a responsive
web application connected to the existing
FastAPI backend and SQLite database.

The application provides a graphical interface
for managing software issues.

## 2. Technologies

- HTML5
- CSS3
- Jinja2
- Python
- FastAPI
- SQLAlchemy
- SQLite

## 3. Application Features

- Interactive dashboard
- Issue creation
- Issue details
- Issue editing
- Issue deletion
- Status updates
- Search and filtering
- Priority sorting
- Responsive design
- Input validation
- Success and error messages

## 4. Application Pages

| Page | Description |
|---|---|
| Dashboard | Display issues and statistics |
| Create Issue | Submit a new issue |
| Edit Issue | Modify issue information |
| Issue Details | Display complete issue details |

## 5. Dashboard Statistics

The dashboard displays four statistical cards:

- Total Issues
- Open Issues
- Closed Issues
- High Priority Issues

The statistics are calculated using database records.

## 6. Application Structure

| File | Responsibility |
|---|---|
| base.html | Shared layout and navigation |
| index.html | Dashboard and issue list |
| create.html | Issue submission form |
| edit.html | Issue editing form |
| details.html | Issue details |
| style.css | Styling and responsive design |
| web.py | Web routes and database integration |

## 7. Application Workflow

```mermaid
flowchart TD
    A[User] --> B[Dashboard]
    B --> C[Create Issue]
    C --> D[Validate Input]
    D -->|Valid| E[Save to Database]
    D -->|Invalid| F[Display Error]
    F --> C
    E --> B
    B --> G[Search and Filter]
    B --> H[View Details]
    H --> I[Edit Issue]
    I --> J[Update Database]
    J --> B
    B --> K[Delete Issue]
    K --> L[Confirm Deletion]
    L -->|Confirmed| J
    L -->|Cancelled| B
```

## 8. Test Cases

| ID | Test Case | Expected Result |
|---|---|---|
| TC01 | Create issue | Issue saved successfully |
| TC02 | View issue | Correct details displayed |
| TC03 | Edit issue | Changes saved |
| TC04 | Delete issue | Issue removed |
| TC05 | Search by title | Matching issues displayed |
| TC06 | Filter by priority | Correct issues displayed |
| TC07 | Update status | Status updated |
| TC08 | Empty title | Validation error |
| TC09 | Refresh page | Saved data remains available |
| TC10 | Mobile screen | Layout adjusts correctly |
| TC11 | Search with no matches | Empty result message displayed |
| TC12 | Cancel deletion | Issue remains available |

## 9. Application Screenshots

### Dashboard

![Dashboard](screenshots/dashboard.png)

### Create Issue

![Create Issue](screenshots/create.png)

### Edit Issue

![Edit Issue](screenshots/edit.png)

### Issue Details

![Issue Details](screenshots/details.png)

### Search and Filtering

![Search Results](screenshots/search.png)

## 10. Installation

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python -m uvicorn backend.main:app --reload
```

## 11. Application URL

http://127.0.0.1:8000/dashboard

## 12. Database Integration

The web application uses the existing CRUD
operations to communicate with the SQLite database.

SQLAlchemy manages database records and
Pydantic validates submitted information.

## 13. Current Limitations

The application currently uses a demonstration
account for local development.

Authentication and access control are planned
for Week 6.

## 14. Next Development Phase

Week 5 will introduce machine learning
for automatic software issue classification.
# System Architecture

## DevInsight AI Lite

The system follows a layered architecture
that separates the user interface, business logic,
machine learning services and database operations.

## Architecture Diagram

```mermaid
flowchart TD

    U[User]

    B[Web Browser]

    F[Frontend: HTML, CSS, Bootstrap]

    API[Backend: FastAPI]

    V[Input Validation: Pydantic]

    S[Issue Management Service]

    AUTH[Authentication and Authorization]

    ML[Machine Learning Service]

    C[Issue Classification]

    D[Duplicate Detection]

    ORM[SQLAlchemy ORM]

    DB[(Relational Database)]

    U --> B
    B <--> F
    F <-->|HTTP Requests and Responses| API

    API <--> AUTH
    AUTH <--> ORM

    API --> V
    V --> S

    S <--> ORM
    ORM <--> DB

    S <--> ML

    ML --> C
    ML --> D

    S --> API
```

## 1. Presentation Layer

The presentation layer provides the user
interface through a web browser.

Technologies:

- HTML
- CSS
- Bootstrap
- Jinja2
- JavaScript

Responsibilities:

- Display issue information.
- Collect user input.
- Display validation errors.
- Display search results.
- Provide responsive pages.

## 2. Backend Layer

The backend processes application requests
using FastAPI.

Responsibilities:

- Handle API requests.
- Validate incoming data.
- Manage software issues.
- Apply business rules.
- Handle authentication.
- Enforce user permissions.

## 3. Database Layer

The database layer stores application data
using SQLAlchemy.

Databases:

- SQLite for local development.
- PostgreSQL for deployment.

Responsibilities:

- Store user accounts.
- Store software issues.
- Store categories.
- Store duplicate suggestions.
- Maintain data integrity.

## 4. Machine Learning Layer

The machine learning layer analyzes issue text.

Proposed technologies:

- Scikit-learn
- TF-IDF
- Logistic Regression
- Cosine Similarity

Responsibilities:

- Predict issue categories.
- Compare issue descriptions.
- Suggest potential duplicates.

## 5. Security Layer

The application will implement:

- Password hashing.
- User authentication.
- Role-based access control.
- Input validation.
- Environment-based configuration.

## 6. Example Request Workflow

1. The user submits an issue through the browser.
2. FastAPI receives the request.
3. The backend verifies user permissions.
4. Pydantic validates the input.
5. SQLAlchemy stores the issue.
6. The machine learning service analyzes the text.
7. The backend stores available predictions.
8. The browser displays the result.

## 7. Architecture Decisions

FastAPI will provide the backend API.

SQLAlchemy will separate database operations
from business logic.

The machine learning service will remain
separate from issue management so that
issues can still be saved if prediction fails.
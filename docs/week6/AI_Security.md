# Week 6 - AI Integration and Security

## DevInsight AI Lite

### Student Information

- Name: Nibal Ahmad Saleh Jaber
- University: Jadara University
- Major: Software Engineering

## 1. Introduction

This week focuses on integrating the trained
machine learning model into the web application
and implementing authentication, authorization
and duplicate issue detection.

The application automatically predicts issue
categories and identifies potentially similar
software reports.

## 2. Objectives

- Integrate the trained machine learning model.
- Implement automatic issue classification.
- Detect potentially duplicate issues.
- Implement user registration and login.
- Protect passwords using secure hashing.
- Implement JWT authentication.
- Apply role-based access control.
- Protect sensitive configuration information.

## 3. Technologies Used

- Python
- FastAPI
- SQLAlchemy
- Scikit-learn
- TF-IDF
- Logistic Regression
- Cosine Similarity
- Joblib
- PyJWT
- Argon2
- Python-dotenv
- Pydantic

## 4. Machine Learning Integration

The trained machine learning pipeline from
Week 5 is loaded using Joblib.

When a user submits a new issue through
the web interface, the system combines
the issue title and description.

The text is passed to the trained model
to predict the appropriate category.

The predicted category is stored in
the relational database.

### Supported Categories

- Authentication
- Database
- User Interface
- Performance
- Other

### Previous Model Evaluation

| Metric | Result |
|---|---:|
| Accuracy | 86.67% |
| Precision | 89.17% |
| Recall | 86.67% |
| F1 Score | 86.95% |

These results were obtained using the
synthetic testing dataset from Week 5.

## 5. AI Classification Workflow

```mermaid
flowchart TD

    A[User Submits Issue] --> B[Validate Input]

    B --> C[Combine Title and Description]

    C --> D[TF-IDF Vectorization]

    D --> E[Logistic Regression]

    E --> F[Predict Category]

    F --> G[Save Category in Database]

    G --> H[Display Category on Dashboard]
```

## 6. Duplicate Detection

The duplicate detection service uses
TF-IDF and Cosine Similarity to compare
new software issues with existing issues.

The similarity score ranges from 0 to 1.

### Similarity Threshold

The initial threshold is 0.60.

| Similarity Score | Decision |
|---|---|
| 100% | Possible duplicate |
| 85% | Possible duplicate |
| 60% | Possible duplicate |
| 40% | No suggestion |
| 0% | No suggestion |

Issues with a similarity score of 60%
or higher are stored as potential duplicates.

The system does not automatically delete
duplicate reports.

The threshold is an initial design choice
and requires further evaluation using
additional labeled examples.

## 7. Duplicate Detection Workflow

```mermaid
flowchart TD

    A[New Issue] --> B[Retrieve Existing Issues]

    B --> C[TF-IDF Vectorization]

    C --> D[Calculate Cosine Similarity]

    D --> E{Score at least 60 percent}

    E -->|Yes| F[Save Duplicate Suggestion]

    E -->|No| G[No Suggestion]

    F --> H[Display Similar Issues]

    G --> I[Save Issue Normally]
```

## 8. Authentication

The application supports user registration,
login and logout.

### Registration

Users provide:

- Full name
- Email address
- Password
- Password confirmation

The system validates registration information
and rejects duplicate email addresses.

New accounts receive the Reporter role.

### Login

The system verifies the submitted email
and password.

Successful authentication generates a
signed JWT access token.

### Logout

The application removes the authentication
cookie from the browser.

## 9. Password Security

Passwords are protected using Argon2
through the pwdlib library.

Plain-text passwords are not stored
in the database.

Password verification is performed by
comparing the submitted password with
the stored password hash.

## 10. JWT Authentication

JSON Web Tokens are used to identify
authenticated users.

| Configuration | Value |
|---|---|
| Algorithm | HS256 |
| Default Expiration | 30 Minutes |
| Token Storage | HTTP-only Cookie |
| SameSite | Lax |
| Secure Cookie | Enabled for HTTPS |

The secret key is loaded from environment
configuration and must remain private.

## 11. Role-Based Access Control

The application supports two user roles.

### Reporter

- Create issues.
- View issues.
- Search and filter issues.
- Edit their own issues.
- View AI classifications.
- View duplicate suggestions.

### Administrator

- View all issues.
- Create issues.
- Edit all issues.
- Delete issues.
- Update issue status.

## 12. Permissions Matrix

| Feature | Reporter | Administrator |
|---|---|---|
| Login | Yes | Yes |
| View Issues | Yes | Yes |
| Create Issues | Yes | Yes |
| Edit Own Issues | Yes | Yes |
| Edit Other Users' Issues | No | Yes |
| Delete Issues | No | Yes |
| Change Status | No | Yes |
| View AI Category | Yes | Yes |
| View Similar Issues | Yes | Yes |
| Logout | Yes | Yes |

## 13. Authentication Workflow

```mermaid
flowchart TD

    A[Login Request] --> B[Validate Credentials]

    B --> C{Valid Credentials}

    C -->|No| D[Return Login Error]

    C -->|Yes| E[Generate JWT]

    E --> F[Store HTTP-only Cookie]

    F --> G[Access Dashboard]

    G --> H[Check User Permissions]

    H --> I{Authorized}

    I -->|Yes| J[Execute Operation]

    I -->|No| K[Return 403 Forbidden]
```

## 14. Input Validation

The application uses multiple validation layers.

- HTML form validation.
- Server-side validation.
- Pydantic schemas.
- Database constraints.

Validation rules include:

- Required issue titles.
- Valid email addresses.
- Password length requirements.
- Matching password confirmation.
- Valid priority values.
- Valid issue status values.
- Unique email addresses.

## 15. HTTP Status Codes

| Code | Description |
|---|---|
| 200 | Successful request |
| 201 | Resource created |
| 303 | Redirect |
| 401 | Authentication required |
| 403 | Permission denied |
| 404 | Resource not found |
| 422 | Invalid input |
| 500 | Internal server error |

## 16. Security and Privacy

The application implements the following
security measures:

- Password hashing.
- Signed JWT tokens.
- Token expiration.
- HTTP-only cookies.
- Role-based permissions.
- Server-side input validation.
- Environment-based secrets.
- Database access through SQLAlchemy.
- Restricted editing and deletion operations.

Sensitive files such as .env and local
database files are excluded from Git.

## 17. Security and AI Test Cases

| ID | Test Case | Expected Result |
|---|---|---|
| TC01 | Valid registration | Account created |
| TC02 | Duplicate email | Registration rejected |
| TC03 | Valid login | Dashboard displayed |
| TC04 | Incorrect password | Login rejected |
| TC05 | Unauthenticated API request | 401 |
| TC06 | Reporter deletes issue | 403 |
| TC07 | Reporter edits another user's issue | 403 |
| TC08 | Administrator updates status | Success |
| TC09 | User logs out | Login page displayed |
| TC10 | Submit database error | Database category predicted |
| TC11 | Submit identical issue text | 100% similarity expected |
| TC12 | Submit unrelated text | No duplicate suggestion expected |
| TC13 | Expired token | Authentication required |

## 18. Classification Example

### Input

Title:

    Database Connection Error

Description:

    Database connection failed

Priority:

    High

### Observed Output

    AI Category: Database
    Status: Open

## 19. Project Files

| File | Responsibility |
|---|---|
| ai_service.py | Machine learning inference |
| similarity.py | Duplicate detection |
| security.py | Password hashing and JWT |
| auth.py | Authentication routes |
| permissions.py | Authorization rules |
| web.py | Web application integration |
| login.html | Login interface |
| register.html | Registration interface |
| details.html | AI results and duplicate suggestions |

## 20. Installation

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a local .env file using .env.example.

Generate a private secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Train the classification model if required:

```bash
python ml/train_model.py
```

Run the application:

```bash
python -m uvicorn backend.main:app --reload
```

## 21. Application Links

- Login: http://127.0.0.1:8000/login
- Register: http://127.0.0.1:8000/register
- Dashboard: http://127.0.0.1:8000/dashboard
- API Documentation: http://127.0.0.1:8000/docs

## 22. Current Limitations

- The classifier uses a small synthetic dataset.
- Text similarity depends on shared vocabulary.
- The similarity threshold requires further testing.
- Existing predictions are not automatically
  recalculated after editing issue descriptions.
- AI integration currently applies to web submissions.
- Logout clears the browser cookie without
  revoking previously issued tokens.
- Additional CSRF protection and login rate
  limiting should be implemented before public use.

## 23. Conclusion

Week 6 integrates machine learning classification,
duplicate detection, authentication and
role-based access control into DevInsight AI Lite.

The next development phase focuses on
automated testing and deployment.
## 24. Application Screenshots

### Login Page

![Login](screenshots/login.png)

### Registration Page

![Register](screenshots/register.png)

### Dashboard

![Dashboard](screenshots/dashboard.png)

### AI Classification

![Classification](screenshots/classification.png)

### Duplicate Detection

![Duplicate Detection](screenshots/duplicate.png)

### Authentication Error

![401 Error](screenshots/401.png)

### Authorization Error

![403 Error](screenshots/403.png)
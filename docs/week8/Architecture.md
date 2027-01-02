# System Architecture

## 1. Project Information

- Project Name: DevInsight AI Lite
- Student Name: Nibal Ahmad Saleh Jaber
- Student ID: 202310540
- University: Jadara University

## 2. Architecture Overview

DevInsight AI Lite follows a layered architecture
that separates the user interface, business logic,
artificial intelligence and database operations.

The application is developed using FastAPI and
deployed on Render with Neon PostgreSQL storage.

## 3. System Architecture Diagram

```mermaid
flowchart TD
    A["User"] --> B["Web Browser"]
    B --> C["HTML, CSS and Jinja2"]
    C --> D["FastAPI Backend"]
    D --> E["Authentication and Authorization"]
    D --> F["Issue Management"]
    D --> G["AI Services"]
    F --> H["SQLAlchemy ORM"]
    G --> I["Machine Learning Model"]
    G --> J["Duplicate Detection"]
    H --> K["Neon PostgreSQL"]
```

## 4. Architecture Layers

### 4.1 Presentation Layer

The presentation layer provides the user interface.

Technologies:

- HTML
- CSS
- Jinja2 Templates

Responsibilities:

- User registration and login.
- Issue creation and editing.
- Dashboard statistics.
- Search and filtering.
- Displaying AI predictions.
- Displaying duplicate suggestions.

### 4.2 Application Layer

The application layer handles business logic
and communication between system components.

Technologies:

- Python
- FastAPI
- Pydantic

Responsibilities:

- Processing HTTP requests.
- Validating user input.
- Managing CRUD operations.
- Applying authorization rules.
- Integrating AI services.

### 4.3 Artificial Intelligence Layer

The AI layer provides automated issue analysis.

Technologies:

- Scikit-learn
- TF-IDF
- Logistic Regression
- Cosine Similarity
- Joblib

Responsibilities:

- Text feature extraction.
- Issue classification.
- Similarity calculation.
- Duplicate issue suggestions.

### 4.4 Data Access Layer

The data access layer manages communication
with the database using SQLAlchemy ORM.

Responsibilities:

- Creating database sessions.
- Reading and writing records.
- Managing relationships.
- Handling database transactions.

### 4.5 Database Layer

The application supports two database environments.

| Environment | Database |
|-------------|----------|
| Local Development | SQLite |
| Cloud Deployment | Neon PostgreSQL |

## 5. Database Architecture

The database contains four main tables.

| Table | Purpose |
|-------|---------|
| Users | Store user accounts and roles |
| Issues | Store software issue reports |
| Categories | Store issue categories |
| Duplicate Suggestions | Store potential duplicate relationships |

## 6. Entity Relationship Diagram

```mermaid
erDiagram
    USERS ||--o{ ISSUES : reports
    CATEGORIES o|--o{ ISSUES : classifies
    ISSUES ||--o{ DUPLICATE_SUGGESTIONS : source
    ISSUES ||--o{ DUPLICATE_SUGGESTIONS : target

    USERS {
        int user_id PK
        string full_name
        string email UK
        string password_hash
        string role
        datetime created_at
    }

    ISSUES {
        int issue_id PK
        string title
        string description
        string priority
        string status
        int user_id FK
        int category_id FK
        datetime created_at
        datetime updated_at
    }

    CATEGORIES {
        int category_id PK
        string category_name UK
        string description
    }

    DUPLICATE_SUGGESTIONS {
        int suggestion_id PK
        int issue_id FK
        int duplicate_issue_id FK
        float similarity_score
    }
```

The diagram represents the logical database design.
The SQLAlchemy models define the physical schema.

## 7. Issue Creation Workflow

```mermaid
flowchart TD
    A["User logs in"] --> B["Create New Issue"]
    B --> C["Enter issue information"]
    C --> D{"Valid input?"}
    D -- No --> E["Display validation error"]
    E --> C
    D -- Yes --> F["Process issue"]
    F --> G["Predict category"]
    G --> H["Check similar issues"]
    H --> I["Save issue and suggestions"]
    I --> J["Display dashboard"]
```

## 8. Machine Learning Architecture

```mermaid
flowchart TD
    A["Labeled Dataset"] --> B["Train and Test Split"]
    B --> C["Training Data"]
    B --> D["Testing Data"]
    C --> E["TF-IDF Vectorization"]
    E --> F["Logistic Regression"]
    F --> G["Trained Pipeline"]
    G --> H["Model Evaluation"]
    D --> H
    G --> I["Saved Joblib Model"]
    I --> J["FastAPI Integration"]
    J --> K["Issue Classification"]
```

### Classification Categories

- Authentication
- Database
- Performance
- User Interface
- Other

### Model Configuration

| Parameter | Value |
|-----------|-------|
| Dataset Size | 150 |
| Training Size | 120 |
| Testing Size | 30 |
| Training Ratio | 80% |
| Testing Ratio | 20% |
| Random State | 42 |
| Model Accuracy | 86.67% |
| Duplicate Threshold | 0.60 |

## 9. Security Architecture

The application uses authentication and authorization
to protect restricted operations.

Security mechanisms include:

- Password hashing using Argon2.
- JWT authentication.
- HTTP-only authentication cookies.
- Role-based access control.
- Server-side input validation.
- Environment variables for sensitive configuration.

### Access Control Matrix

| Operation | Reporter | Administrator |
|-----------|----------|---------------|
| Login | Yes | Yes |
| Create Issue | Yes | Yes |
| View Issues | Yes | Yes |
| Edit Own Issue | Yes | Yes |
| Edit Other Issues | No | Yes |
| Delete Issues | No | Yes |
| Change Status | No | Yes |
| Search Issues | Yes | Yes |
| View AI Predictions | Yes | Yes |

## 10. Deployment Architecture

```mermaid
flowchart TD
    A["Developer"] --> B["GitHub Repository"]
    B --> C["GitHub Actions"]
    C --> D["Automated Tests"]
    B --> E["Render Web Service"]
    E --> F["FastAPI Application"]
    F --> G["Neon PostgreSQL"]
    F --> H["Trained AI Model"]
    I["End User"] -->|HTTPS| E
```

## 11. Main Project Components

| File | Responsibility |
|------|----------------|
| backend/main.py | FastAPI application and API routes |
| backend/database.py | Database connection |
| backend/models.py | Database models |
| backend/schemas.py | Data validation |
| backend/crud.py | Database operations |
| backend/web.py | Web routes |
| backend/auth.py | User authentication |
| backend/security.py | Password and token security |
| backend/permissions.py | Access control |
| backend/ai_service.py | AI predictions |
| backend/similarity.py | Duplicate detection |
| ml/train_model.py | Model training |
| requirements.txt | Project dependencies |

## 12. Environment Configuration

| Variable | Purpose |
|----------|---------|
| DATABASE_URL | PostgreSQL connection |
| SECRET_KEY | JWT signing key |

Sensitive values must never be committed
to the GitHub repository.

## 13. Architecture Benefits

- Separation of responsibilities.
- Improved maintainability.
- Reusable application components.
- Support for automated testing.
- Flexible database configuration.
- Independent machine learning integration.

## 14. Conclusion

The system architecture integrates web development,
database management, artificial intelligence,
authentication and cloud deployment.

The modular structure supports future improvements,
maintenance and further development.
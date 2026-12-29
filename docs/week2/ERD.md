# Entity Relationship Diagram

## DevInsight AI Lite

The database stores users, issues, categories
and duplicate suggestions.

```mermaid
erDiagram

    USERS ||--o{ ISSUES : reports

    CATEGORIES o|--o{ ISSUES : classifies

    ISSUES ||--o{ DUPLICATE_SUGGESTIONS : source

    ISSUES ||--o{ DUPLICATE_SUGGESTIONS : candidate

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
        int source_issue_id FK
        int candidate_issue_id FK
        float similarity_score
        datetime created_at
    }
```

## 1. Users Table

Stores user account information.

| Attribute | Description |
|---|---|
| user_id | Primary key |
| full_name | User's full name |
| email | Unique email address |
| password_hash | Hashed password |
| role | Reporter or Administrator |
| created_at | Account creation date |

## 2. Issues Table

Stores reported software issues.

| Attribute | Description |
|---|---|
| issue_id | Primary key |
| title | Issue title |
| description | Issue details |
| priority | High, Medium or Low |
| status | Open or Closed |
| user_id | Foreign key referencing Users |
| category_id | Optional foreign key referencing Categories |
| created_at | Creation date |
| updated_at | Last modification date |

## 3. Categories Table

Stores software issue categories.

Examples of proposed categories:

- Authentication
- Database
- User Interface
- Performance
- Other

## 4. Duplicate Suggestions Table

Stores potential duplicate relationships
between reported issues.

Each suggestion contains two issue IDs
and a similarity score.

## Relationships

### Users and Issues

One-to-Many (1:M)

One user can report multiple issues.
Each issue belongs to one user.

### Categories and Issues

One-to-Many (1:M)

One category can contain multiple issues.
Each issue can have zero or one category.

### Issues and Duplicate Suggestions

Many-to-Many (M:N)

An issue may be similar to several other issues.

The Duplicate Suggestions table connects
source issues with candidate issues.

## Database Constraints

- Primary keys must be unique.
- Email addresses must be unique.
- Foreign keys must reference existing records.
- Issue titles cannot be empty.
- Similarity scores must be between 0 and 1.
- An issue cannot be a duplicate of itself.
- Each source and candidate pair must be unique.
- Category ID may be null before classification.
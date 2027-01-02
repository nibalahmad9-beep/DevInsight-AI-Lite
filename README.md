# DevInsight AI Lite

## Week 1 - Python Foundations

### Student Information

- Name: Nibal Ahmad Saleh Jaber
- Student ID: 202310540
- University: Jadara University
- Major: Software Engineering
- GitHub Username: nibalahmad9-beep

## Project Description

This project is a Python Issue-Processing Utility
developed as part of the field training program.

The application reads software issue records,
validates their information, searches and sorts
issues, and generates a useful summary.

## Features

- Read issues from a JSON file.
- Validate issue information.
- Prevent duplicate IDs.
- Search issues by title.
- Sort issues by priority.
- Generate issue statistics.
- Handle file errors and invalid JSON.

## Technologies Used

- Python
- JSON
- Visual Studio Code

## Programming Concepts

- Object-Oriented Programming
- Functions
- Modules
- Lists
- Dictionaries
- Sets
- Exception Handling

## Project Structure

- src/main.py: Main application.
- src/issue.py: Issue class.
- src/operations.py: Processing functions.
- data/issues.json: Sample data.
- docs/complexity.md: Complexity analysis.

## Installation

1. Install Python 3.10 or later.
2. Open the project folder in VS Code.
3. Create a virtual environment.

    python -m venv .venv

## How to Run

Run the following command from the project folder
on Windows.

    .\.venv\Scripts\python.exe src\main.py

No external libraries are required.

## Sample Input

Search keyword:

    error

## Expected Output

    Total Issues: 5
    Open Issues: 3
    Closed Issues: 2

Search Results:

    Login Error
    Database Error

## Validation Test Cases

- Empty list: Display zero issues.
- Missing title: Reject the record.
- Duplicate ID: Reject the duplicate.
- Invalid priority: Reject the record.
- Invalid status: Reject the record.
- Invalid JSON: Display an error message.

## Big-O Complexity

The summary operation has O(n) time complexity
because it visits every issue once.

Its extra space complexity is O(1).

More details are available in
[Complexity Analysis](docs/complexity.md).

## Week 1 Source Code

[View Source Code](src/)


---

# Week 2 - Requirements and Design

## Objective

Define the software requirements and system
architecture for DevInsight AI Lite.

## Documentation

- [Software Requirements Specification](docs/week2/SRS.md)
- [User Stories and Acceptance Criteria](docs/week2/user_stories.md)
- [Use Case Diagram](docs/week2/use_case.md)
- [Entity Relationship Diagram](docs/week2/ERD.md)
- [System Architecture](docs/week2/architecture.md)
- [Product Backlog](docs/week2/backlog.md)
- [Requirements Traceability Matrix](docs/week2/traceability.md)

## Project Management

- [GitHub Issues](https://github.com/nibalahmad9-beep/DevInsight-AI-Lite/issues)

## Tools

- Visual Studio Code
- GitHub
- Markdown
- Mermaid

## Week 2 - Project Board

[View Project Board](https://github.com/users/nibalahmad9-beep/projects/1/views/1)

---

# Week 3 - Backend and Database

## Objective

Develop a REST API with persistent database
storage using FastAPI and SQLAlchemy.

## Implemented Features

- Database connection
- Database relationships
- CRUD operations
- Input validation
- Error handling
- Swagger API documentation

## Backend Files

- [Database Connection](backend/database.py)
- [Database Models](backend/models.py)
- [Validation Schemas](backend/schemas.py)
- [CRUD Operations](backend/crud.py)
- [FastAPI Application](backend/main.py)

## Documentation

[Week 3 API Documentation](docs/week3/API_Documentation.md)

## Installation

```bash
python -m pip install -r requirements.txt
```

## Run Server

```bash
python -m uvicorn backend.main:app --reload
```

## Swagger UI

http://127.0.0.1:8000/docs

---

# Week 4 - Full-Stack Web Application

## Objective

Develop a responsive web interface connected
to the existing backend and database.

## Features

- Dashboard statistics
- Create, view, edit and delete issues
- Search and filtering
- Priority sorting
- Status management
- Responsive design
- Form validation

## Frontend

- [HTML Templates](backend/templates/)
- [CSS Styles](backend/static/style.css)

## Backend Integration

- [Web Routes](backend/web.py)

## Documentation

[Week 4 Documentation](docs/week4/Web_Application.md)

## Application Preview

![Dashboard](docs/week4/screenshots/dashboard.png)

## Run Application

```bash
python -m uvicorn backend.main:app --reload
```

Open the application at:

http://127.0.0.1:8000/dashboard

---

# Week 5 - Applied Machine Learning

## Objective

Develop a machine learning classifier to
automatically categorize software issues.

## Machine Learning Technologies

- TF-IDF
- Logistic Regression
- Scikit-learn
- Pandas
- Joblib
- Matplotlib
- Seaborn

## Dataset

- Total Samples: 150
- Training Samples: 120
- Testing Samples: 30
- Categories: 5
- Data Source: Synthetic educational examples

## Model Performance

| Metric | Result |
|---|---:|
| Baseline Accuracy | 20.00% |
| Accuracy | 86.67% |
| Weighted Precision | 89.17% |
| Weighted Recall | 86.67% |
| Weighted F1 Score | 86.95% |

## Performance Visualization

![Performance Chart](ml/results/performance_chart.png)

## Confusion Matrix

![Confusion Matrix](ml/results/confusion_matrix.png)

## Machine Learning Files

- [Dataset](data/issues_dataset.csv)
- [Training Model](ml/train_model.py)
- [Prediction Script](ml/predict.py)
- [Evaluation Results](ml/results/evaluation.txt)
- [Error Analysis](ml/results/errors.csv)
- [ML Documentation](docs/week5/ML_Documentation.md)

## Train Model

```bash
python ml/train_model.py
```

## Test Predictions

```bash
python ml/predict.py
```
---

# Week 6 - AI Integration and Security

## Implemented Features

- Automatic issue classification
- Machine learning model integration
- Duplicate issue detection
- Cosine similarity
- User registration
- User login and logout
- Password hashing
- JWT authentication
- Role-based access control
- Input validation

## Technologies

- FastAPI
- Scikit-learn
- TF-IDF
- Logistic Regression
- Argon2
- PyJWT
- SQLAlchemy

## Source Code

- [AI Service](backend/ai_service.py)
- [Duplicate Detection](backend/similarity.py)
- [Security](backend/security.py)
- [Authentication](backend/auth.py)
- [Permissions](backend/permissions.py)
- [Web Integration](backend/web.py)

## Documentation

[Week 6 Documentation](docs/week6/AI_Security.md)

## Application Preview

![Dashboard](docs/week6/screenshots/dashboard.png)

![Duplicate Detection](docs/week6/screenshots/duplicate.png)

## Environment Configuration

Copy .env.example to .env and configure
a unique private secret key.

Never commit the actual .env file.

## Run Application

```bash
python -m uvicorn backend.main:app --reload
```
# Week 7 - Testing and Free Deployment

## Objective

Automate software testing and deploy DevInsight AI Lite
as a publicly accessible web application with persistent
cloud database storage.

## Technologies

- Pytest
- GitHub Actions
- FastAPI
- Render
- Neon PostgreSQL
- SQLAlchemy

## Live Application

- [Live Website](https://devinsight-ai-lite-20pc.onrender.com/login)
- [Dashboard](https://devinsight-ai-lite-20pc.onrender.com/dashboard)
- [Health Check](https://devinsight-ai-lite-20pc.onrender.com/health)
- [API Documentation](https://devinsight-ai-lite-20pc.onrender.com/docs)

## Run Automated Tests

    python -m pytest tests -v

## Continuous Integration

Automated tests run on every push and pull request
to the main branch.

[GitHub Actions](https://github.com/nibalahmad9-beep/DevInsight-AI-Lite/actions)

## Deployment Documentation

[Testing and Deployment Report](docs/week7/Testing_Deployment.md)

## Screenshots and Evidence

| Evidence | Screenshot |
|----------|------------|
| Automated Tests | [View](docs/week7/screenshots/pytest.png) |
| GitHub Actions | [View](docs/week7/screenshots/github_actions.png) |
| Render Deployment | [View](docs/week7/screenshots/deployment.png) |
| Live Dashboard | [View](docs/week7/screenshots/dashboard.png) |
| Health Check | [View](docs/week7/screenshots/health.png) |
| Data Persistence | [View](docs/week7/screenshots/persistence.png) |

## Deployment Results

- Successful application deployment.
- Successful automated testing.
- AI model loaded successfully.
- Issue classification verified.
- Data persistence verified after redeployment.

## Hosting Limitations

The free hosting service may experience cold-start
delays after periods of inactivity.
# Week 8 - Final Capstone Delivery

## Project Overview

DevInsight AI Lite is an AI-powered software issue
management system developed during an eight-week
field training program.

## Student Information

- Name: Nibal Ahmad Saleh Jaber
- Student ID: 202310540
- University: Jadara University
- Major: Software Engineering
- GitHub: nibalahmad9-beep

## Final Documentation

| Document | Link |
|----------|------|
| Final Project Report | [View](docs/week8/Final_Report.md) |
| Requirements Audit | [View](docs/week8/Requirements_Audit.md) |
| System Architecture | [View](docs/week8/Architecture.md) |
| Final Testing | [View](docs/week8/Final_Testing.md) |
| Model Evaluation | [View](docs/week8/Model_Evaluation.md) |
| Individual Contribution | [View](docs/week8/Individual_Contribution.md) |
| Demonstration Guide | [View](docs/week8/Demo_Guide.md) |

## Project Results

| Metric | Result |
|--------|--------|
| Automated Tests | 27 Passed |
| Failed Tests | 0 |
| Test Pass Rate | 100% |
| Machine Learning Accuracy | 86.67% |
| F1 Score | 86.95% |
| Cloud Deployment | Successful |
| Data Persistence | Verified |

## Live Application

- [Open Website](https://devinsight-ai-lite-20pc.onrender.com/login)
- [API Documentation](https://devinsight-ai-lite-20pc.onrender.com/docs)
- [Health Check](https://devinsight-ai-lite-20pc.onrender.com/health)
- [GitHub Actions](https://github.com/nibalahmad9-beep/DevInsight-AI-Lite/actions)

## Main Features

- User Authentication and Authorization
- Issue Management
- Search and Filtering
- AI-Based Issue Classification
- Duplicate Detection
- Dashboard Statistics
- Persistent Cloud Database
- Automated Testing
- Continuous Integration

## Known Limitations

- Limited machine learning training dataset.
- Possible AI classification errors.
- Free hosting cold-start delays.
- Additional security improvements are recommended.
# Technical Demonstration Guide

## 1. Project Information

- Project Name: DevInsight AI Lite
- Student Name: Nibal Ahmad Saleh Jaber
- Student ID: 202310540
- University: Jadara University
- Major: Software Engineering
- Training Academy: M. Training Academy

## 2. Demonstration Objective

The purpose of this demonstration is to present
the main features of DevInsight AI Lite and explain
the integration of web development, databases,
artificial intelligence and cloud deployment.

## 3. Application Links

- [Live Application](https://devinsight-ai-lite-20pc.onrender.com/login)
- [Dashboard](https://devinsight-ai-lite-20pc.onrender.com/dashboard)
- [API Documentation](https://devinsight-ai-lite-20pc.onrender.com/docs)
- [Health Check](https://devinsight-ai-lite-20pc.onrender.com/health)
- [GitHub Repository](https://github.com/nibalahmad9-beep/DevInsight-AI-Lite)

## 4. Demonstration Preparation

Before starting the demonstration:

- Verify that the deployed application is accessible.
- Prepare a Reporter test account.
- Prepare an authorized Administrator account.
- Open the GitHub repository.
- Prepare fictional issue examples.
- Verify the latest automated testing results.
- Confirm the final release version.

## 5. Demonstration Steps

### Step 1 - Project Introduction

Introduce DevInsight AI Lite as an AI-assisted
software issue management system.

Explain the main objectives:

- Organizing software issues.
- Tracking issue status.
- Automating issue classification.
- Identifying potential duplicate reports.

### Step 2 - User Registration

1. Open the registration page.
2. Enter valid test account information.
3. Submit the registration form.
4. Verify successful registration.

Expected Result:

A new user account is created successfully.

### Step 3 - User Login

1. Open the login page.
2. Enter valid credentials.
3. Click Sign In.
4. Verify dashboard access.

Expected Result:

The authenticated user can access the dashboard.

### Step 4 - Dashboard Overview

Explain the dashboard statistics:

- Total Issues.
- Open Issues.
- Closed Issues.
- High Priority Issues.

Demonstrate the issue management table.

### Step 5 - Create a New Issue

Click New Issue and enter the following information.

| Field | Value |
|-------|-------|
| Title | Login Authentication Error |
| Description | User cannot log in with valid credentials |
| Priority | High |

Submit the form.

Expected Result:

A new issue is saved and displayed on the dashboard.

### Step 6 - AI Classification

Open the newly created issue.

Explain how the trained machine learning model
predicts the issue category.

Expected Category:

Authentication

Compare the actual prediction with the expected
category and explain any differences.

### Step 7 - Duplicate Detection

Create another issue using similar information.

| Field | Value |
|-------|-------|
| Title | Login Authentication Error |
| Description | User cannot log in with valid credentials |
| Priority | Medium |

Open the new issue details.

Expected Result:

The system suggests the matching existing issue
when the similarity threshold is met.

Explain the use of TF-IDF and cosine similarity.

### Step 8 - Search and Filtering

Demonstrate the following operations:

- Search using the keyword Login.
- Filter by High priority.
- Filter by Open status.
- Reset search filters.
- Search for a nonexistent issue.

Expected Result:

The dashboard displays matching records or an
appropriate empty result.

### Step 9 - Edit Issue

1. Select an existing issue owned by the user.
2. Click Edit.
3. Modify the description or priority.
4. Save the changes.
5. Refresh the page.

Expected Result:

Updated information remains available after refresh.

### Step 10 - Status Management

1. Login using an authorized Administrator account.
2. Open an existing test issue.
3. Change its status from Open to Closed.
4. Save the changes.

Expected Result:

The issue status and dashboard statistics are updated.

### Step 11 - Access Control

Demonstrate the difference between Reporter
and Administrator permissions.

| Action | Reporter | Administrator |
|--------|----------|---------------|
| Create Issue | Allowed | Allowed |
| View Issues | Allowed | Allowed |
| Edit Own Issue | Allowed | Allowed |
| Edit Other Issues | Denied | Allowed |
| Delete Issues | Denied | Allowed |
| Change Status | Denied | Allowed |

Demonstrate a denied operation using a test account
and explain the authorization rules.

### Step 12 - Input Validation

Attempt to submit an issue with an empty title.

Expected Result:

The application prevents invalid data submission
and displays validation feedback.

### Step 13 - Delete Issue

1. Login as an authorized Administrator.
2. Select a disposable test issue.
3. Click Delete.
4. Confirm deletion.

Expected Result:

The selected test issue is removed successfully.

### Step 14 - Logout

1. Click Logout.
2. Attempt to access the dashboard again.

Expected Result:

Authentication is required to access protected pages.

## 6. Artificial Intelligence Demonstration

Explain the machine learning pipeline.

- Dataset preparation.
- Training and testing split.
- TF-IDF feature extraction.
- Logistic Regression classification.
- Model evaluation.
- Model integration with FastAPI.

### Model Results

| Metric | Result |
|--------|--------|
| Dataset Size | 150 |
| Training Samples | 120 |
| Testing Samples | 30 |
| Baseline Accuracy | 20.00% |
| Accuracy | 86.67% |
| Precision | 89.17% |
| Recall | 86.67% |
| F1 Score | 86.95% |

[Model Evaluation Report](Model_Evaluation.md)

## 7. Automated Testing Demonstration

Open the project terminal and execute:

    python -m pytest tests -v --tb=short

Previously recorded results:

- Total Tests: 27
- Passed Tests: 27
- Failed Tests: 0
- Warnings: 1
- Execution Time: 2.90 seconds

Explain the purpose of automated testing
and continuous integration.

[Final Testing Report](Final_Testing.md)

## 8. Database Demonstration

Explain the main database tables:

- Users
- Issues
- Categories
- Duplicate Suggestions

Explain the relationships between tables
and the use of primary and foreign keys.

Demonstrate data persistence by retrieving
a previously saved issue after redeployment.

[System Architecture](Architecture.md)

## 9. Cloud Deployment Demonstration

Explain the deployment environment.

| Component | Platform |
|-----------|----------|
| Source Code | GitHub |
| Continuous Integration | GitHub Actions |
| Application Hosting | Render |
| Database Hosting | Neon PostgreSQL |
| Communication | HTTPS |

Open the health check endpoint and verify
the following response:

    {"status":"healthy"}

Explain the cold-start behavior of free hosting.

## 10. Individual Contribution

Present the GitHub commit history and explain
the technical contributions made during training.

Discuss the implementation of:

- Backend development.
- Frontend development.
- Database management.
- Machine learning integration.
- Authentication and authorization.
- Automated testing.
- Cloud deployment.
- Technical documentation.

[Individual Contribution Report](Individual_Contribution.md)

## 11. Known Limitations

- Limited synthetic training dataset.
- Possible incorrect AI predictions.
- Limited duplicate detection accuracy.
- Free hosting cold-start delays.
- Limited computing resources.
- Additional production security improvements
  are required.

## 12. Future Improvements

- Arabic language support.
- Larger training datasets.
- Email notifications.
- Advanced reporting.
- Improved machine learning models.
- Enhanced security mechanisms.

## 13. Suggested Demonstration Schedule

| Activity | Duration |
|----------|----------|
| Project Introduction | 1 minute |
| Authentication | 1 minute |
| Dashboard and CRUD | 3 minutes |
| AI Classification | 2 minutes |
| Duplicate Detection | 1 minute |
| Security and Validation | 2 minutes |
| Testing and Deployment | 2 minutes |
| Individual Contribution | 1 minute |
| Conclusion | 1 minute |
| Total | 14 minutes |

## 14. Conclusion

DevInsight AI Lite demonstrates the integration
of software engineering and artificial intelligence
within a deployed web application.

The project combines issue management, machine
learning, database persistence, access control,
automated testing and cloud deployment.
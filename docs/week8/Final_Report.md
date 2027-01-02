# DevInsight AI Lite
## Final Capstone Project Report

### Student Information

- Student Name: Nibal Ahmad Saleh Jaber
- Student ID: 202310540
- University: Jadara University
- Major: Software Engineering
- Training Academy: M. Training Academy
- GitHub Username: nibalahmad9-beep

## 1. Introduction

DevInsight AI Lite is a web-based issue management
system developed during an eight-week field training
program.

The system helps users report, organize, track and
manage software issues using artificial intelligence
and machine learning techniques.

## 2. Problem Statement

Software development teams often receive large numbers
of issue reports that require manual classification
and review.

Manual issue management can be time-consuming and
may result in duplicate reports and inconsistent
categorization.

DevInsight AI Lite addresses these challenges through
automated classification and duplicate detection.

## 3. Project Objectives

- Develop a functional issue tracking system.
- Provide secure user authentication.
- Implement role-based access control.
- Automate issue classification.
- Detect potentially duplicate issues.
- Maintain persistent database storage.
- Provide automated software testing.
- Deploy the application online.

## 4. System Features

### User Management

- User registration.
- User login and logout.
- Password hashing.
- Role-based authorization.

### Issue Management

- Create issues.
- View issue details.
- Update issues.
- Delete issues with appropriate permissions.
- Search and filter issues.
- Assign priorities and update statuses.

### Artificial Intelligence

- Automatic issue classification.
- TF-IDF text vectorization.
- Logistic Regression classification.
- Cosine similarity for duplicate detection.

### Dashboard

- Total issue count.
- Open and closed issue statistics.
- High-priority issue count.
- Search and filtering functionality.

## 5. Technologies Used

| Component | Technology |
|-----------|------------|
| Programming Language | Python |
| Backend | FastAPI |
| Frontend | HTML, CSS, Jinja2 |
| Database ORM | SQLAlchemy |
| Local Database | SQLite |
| Cloud Database | Neon PostgreSQL |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas |
| Authentication | JWT |
| Testing | Pytest |
| Continuous Integration | GitHub Actions |
| Hosting | Render |
| Version Control | Git and GitHub |

## 6. Machine Learning Results

| Metric | Result |
|--------|--------|
| Dataset Size | 150 |
| Training Samples | 120 |
| Testing Samples | 30 |
| Baseline Accuracy | 20.00% |
| Model Accuracy | 86.67% |
| Precision | 89.17% |
| Recall | 86.67% |
| F1 Score | 86.95% |

The model achieved higher accuracy than the baseline
on the held-out synthetic test dataset.

## 7. Testing and Deployment

The application was tested using Pytest and GitHub
Actions.

The application was successfully deployed using Render
with Neon PostgreSQL for persistent database storage.

Data persistence was verified after redeployment.

Detailed testing evidence is available in the
[Week 7 Report](../week7/Testing_Deployment.md).

## 8. Challenges and Solutions

| Challenge | Solution |
|-----------|----------|
| Persistent storage | Neon PostgreSQL |
| Unauthorized modifications | Role-based access control |
| Manual classification | Machine learning classifier |
| Duplicate reports | Cosine similarity |
| Software regression | Automated testing |
| Hosting costs | Free cloud services |

## 9. Known Limitations

- Limited synthetic training dataset.
- Classification predictions may be incorrect.
- Duplicate detection depends on textual similarity.
- Free hosting may experience cold-start delays.
- Limited cloud computing resources.
- Additional security testing is required before
  production use.

## 10. Future Improvements

- Expand the training dataset.
- Support Arabic issue classification.
- Improve duplicate detection accuracy.
- Add email notifications.
- Implement advanced analytics.
- Improve security and performance.

## 11. Project Links

- [GitHub Repository](https://github.com/nibalahmad9-beep/DevInsight-AI-Lite)
- [Live Application](https://devinsight-ai-lite-20pc.onrender.com/login)
- [API Documentation](https://devinsight-ai-lite-20pc.onrender.com/docs)
- [Health Check](https://devinsight-ai-lite-20pc.onrender.com/health)
- [GitHub Actions](https://github.com/nibalahmad9-beep/DevInsight-AI-Lite/actions)

## 12. Conclusion

DevInsight AI Lite demonstrates the integration of
software engineering, database management, machine
learning, automated testing and cloud deployment
within a single web application.

The project provides a practical foundation for
AI-assisted software issue management and demonstrates
the skills acquired during the field training program.
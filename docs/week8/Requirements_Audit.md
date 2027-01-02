# Requirements Audit

## Project Information

- Project Name: DevInsight AI Lite
- Student Name: Nibal Ahmad Saleh Jaber
- Student ID: 202310540
- Week: 8
- Task: Final Capstone Delivery

## 1. Purpose

The purpose of this document is to review project
requirements, map them to implemented features,
and identify verification evidence and remaining
testing activities.

## 2. Functional Requirements

| ID | Requirement | Implementation | Status |
|----|-------------|----------------|--------|
| FR-01 | User Registration | Registration page | Implemented |
| FR-02 | User Login | Authentication system | Implemented |
| FR-03 | User Logout | Logout functionality | Implemented |
| FR-04 | Create Issues | Issue creation form | Verified |
| FR-05 | View Issues | Dashboard and details page | Verified |
| FR-06 | Update Issues | Edit issue form | Implemented |
| FR-07 | Delete Issues | Administrator access | Implemented |
| FR-08 | Search Issues | Keyword search | Implemented |
| FR-09 | Filter Issues | Priority and status filters | Implemented |
| FR-10 | Issue Priority | High, Medium and Low | Implemented |
| FR-11 | Issue Status | Open and Closed | Implemented |
| FR-12 | AI Classification | Logistic Regression | Verified |
| FR-13 | Duplicate Detection | Cosine Similarity | Implemented |
| FR-14 | Dashboard Statistics | Issue counters | Verified |
| FR-15 | Access Control | Role-based authorization | Implemented |

## 3. Non-Functional Requirements

| ID | Requirement | Implementation | Status |
|----|-------------|----------------|--------|
| NFR-01 | Security | JWT and password hashing | Implemented |
| NFR-02 | Usability | Web interface | Implemented |
| NFR-03 | Maintainability | Modular Python architecture | Implemented |
| NFR-04 | Data Persistence | Neon PostgreSQL | Verified |
| NFR-05 | Availability | Render cloud hosting | Verified at deployment |
| NFR-06 | Testability | Pytest | Implemented |
| NFR-07 | Automation | GitHub Actions | Verified |
| NFR-08 | Input Validation | Pydantic schemas | Implemented |
| NFR-09 | Privacy | Environment variables for secrets | Implemented |
| NFR-10 | Performance | Response time review | Pending final review |

## 4. Weekly Requirements Review

| Week | Task | Evidence |
|------|------|----------|
| Week 1 | Python Foundations | [Source Code](../../src/) |
| Week 2 | Requirements and Design | [Documentation](../week2/) |
| Week 3 | Backend and Database | [API Documentation](../week3/API_Documentation.md) |
| Week 4 | Full-Stack Web Application | [Web Documentation](../week4/) |
| Week 5 | Applied Machine Learning | [Machine Learning](../../ml/) |
| Week 6 | AI Integration and Security | [Backend](../../backend/) |
| Week 7 | Testing and Deployment | [Deployment Report](../week7/Testing_Deployment.md) |
| Week 8 | Final Capstone Delivery | [Final Report](Final_Report.md) |

## 5. Requirements Traceability

| Requirement | Source File | Verification Method |
|-------------|-------------|---------------------|
| Authentication | backend/auth.py | Login and registration tests |
| Authorization | backend/permissions.py | Access control tests |
| Database | backend/database.py | Persistence test |
| CRUD Operations | backend/crud.py | API tests |
| Data Models | backend/models.py | Database inspection |
| Input Validation | backend/schemas.py | Invalid input tests |
| Web Interface | backend/web.py | Browser testing |
| AI Classification | backend/ai_service.py | Prediction tests |
| Duplicate Detection | backend/similarity.py | Similarity tests |
| Security | backend/security.py | Authentication tests |
| Model Training | ml/train_model.py | Model evaluation |
| Continuous Integration | .github/workflows/tests.yml | GitHub Actions |

## 6. Verification Evidence

- [Automated Testing](../week7/screenshots/pytest.png)
- [GitHub Actions](../week7/screenshots/github_actions.png)
- [Deployment](../week7/screenshots/deployment.png)
- [Dashboard](../week7/screenshots/dashboard.png)
- [Health Check](../week7/screenshots/health.png)
- [Data Persistence](../week7/screenshots/persistence.png)

## 7. Status Definitions

- Verified: Supporting test results or observed behavior
  are available.
- Implemented: The feature exists and requires final
  regression verification.
- Pending: Additional verification is required.

## 8. Remaining Final Verification

- [ ] Test user registration and login.
- [ ] Test issue creation and editing.
- [ ] Test issue deletion permissions.
- [ ] Test search and filtering.
- [ ] Test status changes.
- [ ] Test AI classification.
- [ ] Test duplicate suggestions.
- [ ] Test invalid input handling.
- [ ] Test unauthorized access.
- [ ] Review application response times.
- [ ] Run the complete automated test suite.
- [ ] Verify installation from a fresh clone.
- [ ] Confirm the final release identifier.

## 9. Known Limitations

- Small synthetic machine learning dataset.
- Possible classification errors.
- Text-based duplicate detection limitations.
- Free hosting cold-start delays.
- Limited hosting resources.

## 10. Conclusion

The main project requirements have been implemented.

Final regression testing, documentation review and
release verification remain necessary before marking
the final capstone delivery as complete.
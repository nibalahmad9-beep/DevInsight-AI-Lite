# Final Testing Report

## 1. Project Information

- Project Name: DevInsight AI Lite
- Student Name: Nibal Ahmad Saleh Jaber
- Student ID: 202310540
- Testing Date: January 2, 2027

## 2. Testing Objective

The objective of final testing is to verify the
functionality, reliability, security and integration
of the application before final delivery.

## 3. Testing Tools

- Python
- Pytest
- FastAPI TestClient
- GitHub Actions
- Visual Studio Code
- Google Chrome

## 4. Test Execution

The automated test suite was executed using
the following command:

    python -m pytest tests -v --tb=short

## 5. Automated Testing Results

| Metric | Result |
|--------|--------|
| Total Tests | 27 |
| Passed Tests | 27 |
| Failed Tests | 0 |
| Warnings | 1 |
| Execution Time | 2.90 seconds |
| Test Pass Rate | 100% |

### Actual Terminal Output

    27 passed, 1 warning in 2.90s

### Testing Evidence

![Final Tests](screenshots/final_tests.png)

## 6. Automated Test Areas

### API Testing

- API endpoint responses.
- Issue creation.
- Issue retrieval.
- Issue updates.
- Issue deletion.
- Invalid input handling.

### Authentication and Security Testing

- User authentication.
- Password hashing.
- JWT token validation.
- Invalid token handling.
- Unauthorized access.
- Forbidden deletion.
- Reporter status restrictions.
- User logout.

### Artificial Intelligence Testing

- Model loading.
- Issue classification.
- Text similarity.
- Duplicate detection.

## 7. Warning Analysis

One Starlette deprecation warning was reported
during test execution.

The warning concerns the use of HTTPX with
Starlette TestClient.

The warning did not cause any test failures.

Recommended action:

Review and update compatible testing dependencies
during future maintenance.

## 8. Deployment Testing

| Test | Result |
|------|--------|
| Render Deployment | Passed |
| HTTPS Accessibility | Passed |
| Health Check | Passed |
| AI Model Loading | Passed |
| Issue Creation | Passed |
| AI Classification | Passed |
| Data Persistence After Redeployment | Passed |

Deployment evidence is available in the
[Week 7 Testing Report](../week7/Testing_Deployment.md).

## 9. Manual Regression Testing

| ID | Test Case | Status |
|----|-----------|--------|
| TC-01 | User Registration | Pending |
| TC-02 | User Login | Pending |
| TC-03 | Create Issue | Pending |
| TC-04 | Edit Issue | Pending |
| TC-05 | Search Issues | Pending |
| TC-06 | Filter Issues | Pending |
| TC-07 | AI Classification | Pending |
| TC-08 | Duplicate Detection | Pending |
| TC-09 | Access Control | Pending |
| TC-10 | Logout | Pending |
| TC-11 | Invalid Input | Pending |
| TC-12 | Administrator Status Update | Pending |

## 10. Known Limitations

- One dependency deprecation warning.
- Limited synthetic machine learning dataset.
- Free hosting cold-start delays.
- Automated test success does not guarantee
  the absence of all software defects.

## 11. Conclusion

All 27 automated tests passed successfully
with a test pass rate of 100%.

No automated test failures were detected.

Final browser-based regression testing remains
necessary to complete release verification.
## 12. Fresh Clone Verification

The project was cloned from GitHub into a separate
directory to verify reproducibility.

A new virtual environment was created, dependencies
were installed and the automated tests were executed.

| Verification | Result |
|--------------|--------|
| Repository Cloning | Successful |
| Virtual Environment Creation | Successful |
| Dependency Installation | Successful |
| Automated Tests | 27 Passed |
| Failed Tests | 0 |
| Fresh Clone Verification | Passed |

The automated test suite completed successfully
in the newly created environment.
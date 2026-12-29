# Software Requirements Specification (SRS)

## DevInsight AI Lite

### Student Information

- Name: Nibal Ahmad Saleh Jaber
- Student ID: 202310540
- University: Jadara University
- Major: Software Engineering
- Training Week: 2

## 1. Introduction

DevInsight AI Lite is a web-based issue tracking
and analysis system designed to help users manage
software issues efficiently.

The system allows users to report, search, update,
and track software issues.

Machine learning will be integrated to classify
issues and suggest potential duplicate reports.

## 2. Project Objectives

- Improve software issue management.
- Organize reported issues.
- Reduce duplicate reports.
- Improve issue tracking and resolution.
- Support automated issue classification.
- Provide secure access to the system.

## 3. System Users

### Reporter

- Submit new issues.
- View existing issues.
- Search and filter issues.
- Edit their own issues.
- Track issue status.

### Administrator

- Review reported issues.
- Update issue information.
- Change issue status.
- Delete issues.
- Monitor issue statistics.

## 4. Functional Requirements

| ID | Requirement |
|---|---|
| FR01 | Users shall log in using valid credentials. |
| FR02 | Users shall submit new software issues. |
| FR03 | Users shall view issues and their details. |
| FR04 | Users shall search issues by title. |
| FR05 | Users shall filter issues by priority and status. |
| FR06 | Reporters shall edit their own issues. |
| FR07 | Administrators shall delete issues. |
| FR08 | Administrators shall update issue status. |
| FR09 | The system shall validate input data. |
| FR10 | The system shall predict issue categories. |
| FR11 | The system shall suggest possible duplicate issues. |
| FR12 | The system shall display issue statistics. |
| FR13 | Users shall log out securely. |
| FR14 | The system shall enforce role-based permissions. |
| FR15 | The system shall sort issues by priority. |

## 5. Non-Functional Requirements

| ID | Category | Requirement |
|---|---|---|
| NFR01 | Performance | At least 95% of issue list requests shall finish within 2 seconds under a test load of 10 concurrent users and 1000 records on a running server. |
| NFR02 | Security | All stored passwords shall be hashed. |
| NFR03 | Usability | Users shall be able to submit an issue within 3 minutes during usability testing. |
| NFR04 | Reliability | Saved issues shall remain available after restarting the application. |
| NFR05 | Compatibility | Core workflows shall work on Chrome and Edge. |
| NFR06 | Responsiveness | Core pages shall support screen widths from 360px to 1440px without horizontal scrolling. |
| NFR07 | Privacy | Application logs shall exclude passwords and access tokens. |
| NFR08 | Maintainability | Every core API operation shall have at least one automated test. |

## 6. Input Validation Rules

- Issue IDs must be unique positive integers.
- The server generates new issue IDs.
- Issue titles must contain 1 to 150 characters.
- Empty titles are not allowed.
- Priority must be High, Medium or Low.
- Status must be Open or Closed.
- New issues receive Open status.
- Only authorized administrators can change status.

## 7. System Workflow

1. The user logs into the system.
2. The user submits a software issue.
3. The system validates the input.
4. The system stores the issue in the database.
5. The system predicts the issue category.
6. The system suggests potential duplicates.
7. The administrator reviews the issue.
8. The administrator resolves and closes the issue.
9. The reporter views the updated status.

## 8. Alternative Scenarios

- Invalid credentials result in a login error.
- Invalid issue data is rejected.
- Unauthorized actions are denied.
- Searches without matches display an empty result.
- If the model is unavailable, the issue remains
  saved and can be reviewed manually.

## 9. Proposed Technologies

- Python
- FastAPI
- SQLAlchemy
- SQLite
- PostgreSQL
- HTML
- CSS
- Bootstrap
- Jinja2
- Scikit-learn
- GitHub

## 10. Expected Outcome

A functional web application that supports
software issue management, automated classification,
duplicate detection and secure user access.
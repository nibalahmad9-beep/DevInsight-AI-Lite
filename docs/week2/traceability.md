# Requirements Traceability Matrix

## DevInsight AI Lite

The traceability matrix connects software
requirements with user stories, planned features,
backlog tasks and verification methods.

## Functional Requirements

| Requirement | Feature | User Story | Backlog |
|---|---|---|---|
| FR01 | User Login | US01 | BL15 |
| FR02 | Create Issue | US02 | BL05, BL07 |
| FR03 | View Issues | US03 | BL08 |
| FR04 | Search Issues | US04 | BL09 |
| FR05 | Filter Issues | US05 | BL09 |
| FR06 | Edit Issue | US06 | BL10 |
| FR07 | Delete Issue | US07 | BL05, BL16 |
| FR08 | Update Status | US08 | BL10 |
| FR09 | Input Validation | US02, US06 | BL06 |
| FR10 | Issue Classification | US09 | BL11, BL12, BL13 |
| FR11 | Duplicate Detection | US10 | BL14 |
| FR12 | Issue Statistics | US11 | BL17 |
| FR13 | User Logout | US12 | BL15 |
| FR14 | Access Control | US01, US06, US07, US08 | BL16 |
| FR15 | Priority Sorting | US05 | BL09 |

## Non-Functional Requirements

| ID | Requirement | Verification | Backlog |
|---|---|---|---|
| NFR01 | Performance | Response time testing | BL18 |
| NFR02 | Security | Password storage inspection | BL15 |
| NFR03 | Usability | Timed user testing | BL21 |
| NFR04 | Reliability | Restart and retrieve records | BL20 |
| NFR05 | Compatibility | Chrome and Edge testing | BL21 |
| NFR06 | Responsiveness | Screen size testing | BL21 |
| NFR07 | Privacy | Application log inspection | BL21 |
| NFR08 | Maintainability | Automated API test review | BL18 |

## Planned Test Cases

| Test ID | Requirement | Test Scenario | Expected Result |
|---|---|---|---|
| TC01 | FR01 | Enter valid credentials | Login succeeds |
| TC02 | FR01 | Enter invalid credentials | Access denied |
| TC03 | FR02 | Submit valid issue | Issue saved |
| TC04 | FR09 | Submit empty title | Validation error |
| TC05 | FR04 | Search for error | Matching issues displayed |
| TC06 | FR05 | Filter by High | Only high priority issues displayed |
| TC07 | FR06 | Edit own issue | Changes saved |
| TC08 | FR07 | Administrator deletes issue | Issue removed |
| TC09 | FR08 | Close an open issue | Status becomes Closed |
| TC10 | FR10 | Submit issue text | Category predicted when model is available |
| TC11 | FR11 | Submit similar issue text | Duplicate suggestion displayed above threshold |
| TC12 | FR12 | View statistics | Correct counts displayed |
| TC13 | FR13 | Log out | Authentication required again |
| TC14 | FR14 | Reporter attempts deletion | Access denied |
| TC15 | FR15 | Sort mixed priorities | High, Medium, Low order |
| TC16 | FR03 | Open saved issue | Correct details displayed |

## Conclusion

This matrix helps ensure that each requirement
is connected to a planned feature and a method
of verification during development and testing.
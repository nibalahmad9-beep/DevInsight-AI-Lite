# Use Case Diagram

## DevInsight AI Lite

The following diagram represents the interactions
between system users and the application.

```mermaid
flowchart LR

    R[Reporter]
    A[Administrator]

    subgraph System[DevInsight AI Lite]

        UC1([Login])
        UC2([Create Issue])
        UC3([View Issues])
        UC4([Search Issues])
        UC5([Filter and Sort Issues])
        UC6([Edit Own Issue])
        UC7([Delete Issue])
        UC8([Update Status])
        UC9([Predict Category])
        UC10([Suggest Duplicates])
        UC11([View Statistics])
        UC12([Logout])
        UC13([Validate Input])

    end

    R --- UC1
    R --- UC2
    R --- UC3
    R --- UC4
    R --- UC5
    R --- UC6
    R --- UC12

    A --- UC1
    A --- UC3
    A --- UC4
    A --- UC5
    A --- UC7
    A --- UC8
    A --- UC11
    A --- UC12

    UC2 -.->|includes| UC13
    UC6 -.->|includes| UC13
    UC2 -.->|triggers| UC9
    UC2 -.->|triggers| UC10
```

## Actors

### Reporter

The reporter submits software issues, searches
existing reports and tracks issue status.

### Administrator

The administrator reviews issues, manages issue
status, deletes unnecessary reports and monitors
system statistics.

## Main Use Case

### Use Case Name

Submit Software Issue

### Actor

Reporter

### Preconditions

The reporter must be authenticated.

### Main Flow

1. The reporter opens the issue submission form.
2. The reporter enters issue information.
3. The reporter submits the form.
4. The system validates the information.
5. The system saves the issue.
6. The system attempts classification.
7. The system checks for possible duplicates.
8. The system displays a success message.

### Alternative Flow

- Invalid input displays a validation error.
- Unauthenticated access requires login.
- Model failure allows manual review.

### Postconditions

A valid issue is stored in the database
with an Open status.
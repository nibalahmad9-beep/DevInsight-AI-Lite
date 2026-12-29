# User Stories and Acceptance Criteria

## DevInsight AI Lite

## US01 - User Login

As a user, I want to log in so that I can
access the system securely.

### Acceptance Criteria

- Valid credentials provide access.
- Invalid credentials display an error.
- Unauthenticated users cannot access protected pages.

## US02 - Create Issue

As a reporter, I want to submit a new issue
so that I can report software problems.

### Acceptance Criteria

- The user enters a title, description and priority.
- The system generates a unique ID.
- The default status is Open.
- The issue is stored in the database.
- A success message is displayed.
- An empty title is rejected.

## US03 - View Issues

As a user, I want to view reported issues
so that I can monitor existing problems.

### Acceptance Criteria

- The system displays saved issues.
- Each issue shows its ID, title, priority and status.
- Users can open issue details.

## US04 - Search Issues

As a user, I want to search for issues
so that I can find relevant reports quickly.

### Acceptance Criteria

- Search matches issue titles.
- Search is case-insensitive.
- Searching for "error" returns matching titles.
- No matches display a clear message.

## US05 - Filter and Sort Issues

As a user, I want to filter and sort issues
so that I can organize my work.

### Acceptance Criteria

- Users can filter by priority.
- Users can filter by status.
- Priority sorting follows High, Medium and Low.
- Clearing filters displays all available issues.

## US06 - Edit Issue

As a reporter, I want to edit my own issues
so that I can correct inaccurate information.

### Acceptance Criteria

- The reporter can edit the title and description.
- Valid changes are saved.
- Invalid changes are rejected.
- Reporters cannot edit another user's issue.

## US07 - Delete Issue

As an administrator, I want to delete issues
so that I can remove unnecessary reports.

### Acceptance Criteria

- The system requests confirmation.
- Confirmed issues are deleted.
- Cancelled actions preserve the issue.
- Reporters cannot delete issues.

## US08 - Update Issue Status

As an administrator, I want to update issue status
so that users can track progress.

### Acceptance Criteria

- Administrators can change Open to Closed.
- Administrators can reopen closed issues.
- The updated status is saved.
- Reporters cannot change issue status.

## US09 - Automatic Classification

As a user, I want the system to predict
issue categories so that reports are organized.

### Acceptance Criteria

- The model receives issue text.
- The system displays a predicted category.
- The predicted category can be reviewed.
- Model failure does not prevent issue submission.

## US10 - Duplicate Detection

As a user, I want to receive duplicate suggestions
so that I can avoid repeated reports.

### Acceptance Criteria

- The system compares issue text with existing issues.
- Similar issues above a configured threshold
  are displayed as suggestions.
- An issue cannot match itself.
- The system does not automatically delete reports.

## US11 - View Statistics

As an administrator, I want to view issue statistics
so that I can monitor system activity.

### Acceptance Criteria

- The system displays total issues.
- The system displays open issues.
- The system displays closed issues.
- Empty datasets display zero counts.

## US12 - Logout

As a user, I want to log out so that
I can protect my account.

### Acceptance Criteria

- The user can log out successfully.
- The application clears the active login session.
- Protected pages require authentication again.
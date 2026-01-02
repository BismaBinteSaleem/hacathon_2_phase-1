# Feature Specification: Add Task

**Feature Branch**: `add-task`
**Created**: 2026-01-01
**Status**: Draft
**Input**: User Story: As a user, I want to add a new task so I can track what to do.

## User Scenarios & Testing

### User Story 1 - Add Task (Priority: P1)

As a user, I want to add a new task so I can track what to do.

**Why this priority**: Core functionality; without adding tasks, the system is empty.

**Independent Test**: Add a task and verify the success message and ID.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** the user inputs `add "Buy Milk" "Low fat"`, **Then** the system adds the task and displays "Task 'Buy Milk' added successfully! (ID: 1)".
2. **Given** the application is running, **When** the user inputs `add "Walk Dog"`, **Then** the system adds the task with an empty description and displays "Task 'Walk Dog' added successfully! (ID: 2)".
3. **Given** the application is running, **When** the user inputs `add` without a title, **Then** the system displays an error message indicating the title is required.
4. **Given** the application is running, **When** the user inputs `add` with a title longer than 200 characters, **Then** the system displays an error message.

## Requirements

### Functional Requirements

- **FR-001**: The system MUST accept an `add` command with a Title (required) and Description (optional).
- **FR-002**: The Title MUST be between 1 and 200 characters.
- **FR-003**: The system MUST generate a unique, auto-incrementing ID for the new task, starting at 1 (or the next available number).
- **FR-004**: The system MUST set the `completed` status of the new task to `False`.
- **FR-005**: The system MUST add the new task to the global tasks list.
- **FR-006**: The system MUST display a success message in the format: "Task '{Title}' added successfully! (ID: {ID})".
- **FR-007**: The system MUST display an error message if the input validation fails (missing title, title too long).

### Key Entities

- **Task**:
  - `id`: Integer (Auto-incrementing)
  - `title`: String (1-200 characters)
  - `description`: String (Optional)
  - `completed`: Boolean (False)

## Success Criteria

### Measurable Outcomes

- **SC-001**: Valid `add` commands result in a new task in the global list with the correct ID.
- **SC-002**: Invalid `add` commands (missing title) result in an error message and no change to the list.
- **SC-003**: Users receive immediate feedback (success or error) upon command execution.

# Feature Specification: Delete Task

**Feature Branch**: `delete-task`  
**Created**: 2026-01-01  
**Status**: Draft  
**Input**: User description: "As a user, I want to delete a task so I can remove it."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Delete an Existing Task (Priority: P1)

As a user, I want to remove a task from my list using its ID so that I can keep my task list clean and relevant.

**Why this priority**: Core functionality for managing the lifecycle of tasks.

**Independent Test**: Can be tested by adding a task, noting its ID, running the `delete` command, and then verifying the task is no longer in the list.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists, **When** I input `delete 1`, **Then** the system removes the task and shows "Task ID:1 deleted successfully!".

---

### User Story 2 - Handling Deletion of Non-existent Task (Priority: P2)

As a user, I want to be informed if I try to delete a task that doesn't exist.

**Why this priority**: Provides necessary feedback and prevents confusion when an operation cannot be performed.

**Independent Test**: Can be tested by running the `delete` command with an ID that has not been created or has already been deleted.

**Acceptance Scenarios**:

1. **Given** no task with ID 99 exists, **When** I input `delete 99`, **Then** the system shows "Task not found!".

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST support the command format `delete <ID>`.
- **FR-002**: The system MUST remove the task with the matching ID from the global in-memory `tasks` list.
- **FR-003**: The system MUST validate that the provided ID exists before attempting deletion.
- **FR-004**: The system MUST handle invalid ID inputs (e.g., strings) gracefully by displaying "Task not found!" or a specific format error if preferred.

### Key Entities

- **Task**: The entity being removed.
  - `id`: Unique integer used for identification.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Successfully removes a task from the list when a valid ID is provided.
- **SC-002**: Displays the correct success message upon deletion.
- **SC-003**: Correctly handles and reports when a task ID is not found.

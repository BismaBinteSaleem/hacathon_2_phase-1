# Feature Specification: Mark as Complete

**Feature Branch**: `mark-complete`  
**Created**: 2026-01-01  
**Status**: Draft  
**Input**: User description: "As a user, I want to mark a task complete so I can track progress."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Toggle Task Completion (Priority: P1)

As a user, I want to toggle the completion status of a task so I can easily mark it as done or reopen it if needed.

**Why this priority**: Tracking progress is the primary utility of a Todo application. The ability to toggle (rather than just set to True) allows for error correction.

**Independent Test**: Can be tested by creating a task, running `complete <ID>` to mark it "Yes", and running `complete <ID>` again to mark it "No".

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists and is currently incomplete (`completed: False`), **When** the user inputs `complete 1`, **Then** the system updates the task to `completed: True` and displays: "Task ID:1 marked as completed! ✓".
2. **Given** a task with ID 1 exists and is currently complete (`completed: True`), **When** the user inputs `complete 1`, **Then** the system updates the task to `completed: False` and displays: "Task ID:1 marked as incomplete!".

---

### User Story 2 - Handle Invalid Task ID (Priority: P2)

As a user, I want the system to inform me if I provide an ID that does not exist in my list.

**Why this priority**: Prevents user confusion and ensures the application handles missing data gracefully without crashing.

**Independent Test**: Run `complete 999` on an empty list or a list with fewer tasks.

**Acceptance Scenarios**:

1. **Given** no task with ID 999 exists, **When** the user inputs `complete 999`, **Then** the system displays: "Task not found!".

---

### Edge Cases

- **Non-integer ID**: The system should handle inputs like `complete abc` gracefully (per Constitution UX principles).
- **Empty List**: Any ID provided should result in "Task not found!".
- **Case Sensitivity**: The command `complete` should ideally be case-insensitive or handled consistently.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST support the command `complete <id>`.
- **FR-002**: The system MUST toggle the `completed` boolean of the task corresponding to the provided ID.
- **FR-003**: If the task was `False`, it MUST become `True`. If it was `True`, it MUST become `False`.
- **FR-004**: The system MUST display "Task ID:<id> marked as completed! ✓" when status changes to `True`.
- **FR-005**: The system MUST display "Task ID:<id> marked as incomplete!" when status changes to `False`.
- **FR-006**: The system MUST display "Task not found!" if the ID does not match any existing task.

### Key Entities

- **Task**: The object being modified.
  - `id`: Used to identify the record.
  - `completed`: The boolean property being toggled.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Successful toggle of the `completed` state for valid Task IDs.
- **SC-002**: Correct conditional messages displayed based on the resulting state.
- **SC-003**: Graceful error message displayed for invalid or non-existent IDs.

# Feature Specification: Update Task

**Feature Branch**: `update-task`  
**Created**: 2026-01-01  
**Status**: Draft  
**Input**: User description: "As a user, I want to update a task so I can change details."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Update Task Details (Priority: P1)

As a user, I want to update the title or description of an existing task to keep my list accurate.

**Why this priority**: Essential for maintaining and managing the lifecycle of tasks.

**Independent Test**: Can be tested by creating a task, then running the `update` command with a new title and verifying the change in the task list.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists, **When** I input `update 1 "New Title" "New Description"`, **Then** the system updates both fields and shows "Task ID:1 updated successfully!".
2. **Given** a task with ID 1 exists, **When** I input `update 1 "New Title" ""`, **Then** the system updates only the title and shows "Task ID:1 updated successfully!".
3. **Given** a task with ID 1 exists, **When** I input `update 1 "" "New Description"`, **Then** the system updates only the description and shows "Task ID:1 updated successfully!".

---

### User Story 2 - Handling Invalid Updates (Priority: P2)

As a user, I want the system to handle cases where I don't provide updates or provide an incorrect ID.

**Why this priority**: Ensures robust error handling and prevents invalid operations.

**Independent Test**: Can be tested by running the `update` command with an empty title and description or with an ID that doesn't exist.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists, **When** I input `update 1 "" ""`, **Then** the system shows "No updates provided.".
2. **Given** no task with ID 99 exists, **When** I input `update 99 "Title" "Desc"`, **Then** the system shows "Task not found!".

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST support the command format `update ID "Title" "Description"`.
- **FR-002**: The system MUST allow "Title" and "Description" to be optional/empty.
- **FR-003**: The system MUST only update the fields that are provided with non-empty values.
- **FR-004**: The system MUST validate that the provided ID exists in the in-memory `tasks` list.
- **FR-005**: The system MUST handle invalid ID formats (e.g., non-integers) gracefully.

### Key Entities

- **Task**: The core entity being modified.
  - `id`: Unique integer.
  - `title`: String.
  - `description`: String.
  - `completed`: Boolean.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully update an existing task's title and description.
- **SC-002**: The system correctly identifies and rejects update requests for non-existent IDs.
- **SC-003**: The system correctly identifies and informs the user when no update values are provided.

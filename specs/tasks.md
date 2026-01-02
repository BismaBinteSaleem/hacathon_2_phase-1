---
description: "Task list for In-Memory Python Console Todo App"
---

# Tasks: In-Memory Python Console Todo App

**Input**: Design documents from `/specs/features/` and `/specs/plan.md`
**Prerequisites**: specs/plan.md, specs/features/*.md

**Tests**: Tests are strictly manual as per Constitution (Independent Tests).

**Organization**: Tasks are grouped by phase and user story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel
- **[Story]**: Feature/User Story reference (e.g., US-Setup, US-Add, US-List)

## Phase 1: Setup & Foundational (Blocking)

**Purpose**: Project initialization and basic structure.

- [ ] T-001 [US-Setup] Create `main.py` skeleton with global `tasks` list, `main` loop, and `exit` command support.
  - **File**: `main.py`
  - **Output**: Running script that accepts `exit` command.

---

## Phase 2: User Story - Add Task (Priority: P1)

**Goal**: Allow users to add tasks to the list.

**Independent Test**: Add tasks with/without description and verify success message.

### Implementation for Add Task

- [ ] T-002 [US-Add] Implement `add_task` function with title validation (max 200 chars) and ID generation.
  - **File**: `main.py`
  - **Preconditions**: T-001
  - **Output**: `add "Title"` adds task to global list.

---

## Phase 3: User Story - View Task List (Priority: P1)

**Goal**: Allow users to view all tasks.

**Independent Test**: List tasks and verify format.

### Implementation for View Tasks

- [ ] T-003 [P] [US-List] Implement `list_tasks` function to display formatted list of tasks.
  - **File**: `main.py`
  - **Preconditions**: T-001 (Can use dummy data if T-002 not ready, but better after T-002)
  - **Output**: `list` command shows formatted tasks.

---

## Phase 4: User Story - Update Task (Priority: P1)

**Goal**: Allow users to modify task details.

**Independent Test**: Update title/description and verify changes.

### Implementation for Update Task

- [ ] T-004 [P] [US-Update] Implement `update_task` function to modify title/description by ID.
  - **File**: `main.py`
  - **Preconditions**: T-001
  - **Output**: `update <id> ...` modifies task.

---

## Phase 5: User Story - Delete Task (Priority: P1)

**Goal**: Allow users to remove tasks.

**Independent Test**: Delete task and verify removal.

### Implementation for Delete Task

- [ ] T-005 [P] [US-Delete] Implement `delete_task` function to remove task by ID.
  - **File**: `main.py`
  - **Preconditions**: T-001
  - **Output**: `delete <id>` removes task.

---

## Phase 6: User Story - Mark Complete (Priority: P1)

**Goal**: Allow users to toggle task completion status.

**Independent Test**: Toggle completion and verify status change.

### Implementation for Mark Complete

- [ ] T-006 [P] [US-Complete] Implement `complete_task` function to toggle completion status.
  - **File**: `main.py`
  - **Preconditions**: T-001
  - **Output**: `complete <id>` toggles status.

---

## Phase 7: Integration & Polish

**Purpose**: Ensure all commands work together seamlessly.

- [ ] T-007 [P] [US-All] Verify all commands work together in a single session (Add -> List -> Update -> Complete -> Delete -> List).
  - **File**: `main.py` (Manual verification)
  - **Output**: Fully functional application.

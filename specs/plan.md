# Implementation Plan: In-Memory Python Console Todo App

**Branch**: `main` | **Date**: 2026-01-01 | **Spec**: Multiple (see specs/features/)
**Input**: Feature specifications from `/specs/features/`

## Summary

The goal is to build a simple, single-file Python console application for managing a Todo list. The application will be purely in-memory (no persistence), strictly following the project constitution. It will support adding, viewing, updating, deleting, and marking tasks as complete through a command-line interface.

## Technical Context

**Language/Version**: Python 3.12+ (Standard Library only)
**Primary Dependencies**: None (Forbidden by Constitution)
**Storage**: In-memory global list `tasks = []`
**Testing**: Manual verification via CLI interactions (as per Constitution's "Independent Test" scenarios)
**Target Platform**: Console/Terminal (Cross-platform)
**Project Type**: Single script CLI
**Performance Goals**: Instant response for interactive usage
**Constraints**: Single file `main.py`, no external packages, no classes (unless necessary), strict error handling.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Tech Stack**: Python 3.12+ used? ✅
- **No External Packages**: Confirmed. ✅
- **In-Memory Storage**: Global `tasks = []` used. ✅
- **Core Loop**: `add`, `list`, `update`, `delete`, `complete`, `exit` commands planned. ✅
- **Code Style**: Simple, readable, no "clever" one-liners. ✅
- **UX**: Friendly messages and robust error handling planned. ✅

## Project Structure

### Documentation

```text
specs/
├── plan.md              # This file
├── features/            # Feature specifications
│   ├── add-task.md
│   ├── view-tasks.md
│   ├── update-task.md
│   ├── delete-task.md
│   └── mark-complete.md
```

### Source Code

```text
# Root directory
.
├── main.py              # Single entry point containing all logic
└── README.md            # Usage instructions
```

**Structure Decision**: Single-file architecture (`main.py`) chosen to strictly adhere to the "KISS" principle and Constitution guidelines for a simple, portable script.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None      | N/A        | N/A                                 |

## Implementation Details

### 1. Data Structure
Global list of dictionaries:
```python
tasks = []
# Example item:
# {
#     "id": 1,
#     "title": "Buy Milk",
#     "description": "Low fat",
#     "completed": False
# }
```

### 2. Main Loop & Command Parsing
- Infinite `while True` loop.
- Use `input("Command: ")` to get user input.
- `shlex.split()` (or simple string splitting if shlex is too complex for target audience, but `shlex` is standard lib and handles quotes for multi-word titles properly) to parse arguments.
- Match command keyword to functions.

### 3. Feature Functions

#### `add_task(args)`
- **Input**: List of arguments (Title, Description[opt]).
- **Logic**:
  - Validate args (Title required).
  - Generate ID `len(tasks) + 1` (or scan for max ID).
  - Create dict.
  - Append to `tasks`.
  - Print success.

#### `list_tasks()`
- **Input**: None.
- **Logic**:
  - Check if `tasks` is empty.
  - Iterate and print formatted string: `ID:{id} | Title: {title} | Desc: {desc} | Completed: {Yes/No}`.

#### `update_task(args)`
- **Input**: ID, Title[opt], Description[opt].
- **Logic**:
  - Parse ID.
  - Find task by ID.
  - Update fields if provided (non-empty strings).
  - Print success or "Task not found!".

#### `delete_task(args)`
- **Input**: ID.
- **Logic**:
  - Parse ID.
  - Find task index.
  - `pop` or `remove` from list.
  - Print success or "Task not found!".

#### `complete_task(args)`
- **Input**: ID.
- **Logic**:
  - Parse ID.
  - Find task.
  - Toggle `task['completed'] = not task['completed']`.
  - Print "marked as completed" or "marked as incomplete".

#### `exit_app()`
- **Logic**: Break loop/System exit.

### 4. Error Handling
- Wrap command processing in `try/except` to catch `ValueError` (for ID parsing) or `IndexError` (for missing args).
- Print user-friendly error messages (e.g., "Invalid command format", "Task not found").

## Next Steps
1. Create `main.py` skeleton.
2. Implement `add` and `list` features.
3. Implement `update`, `delete`, `complete`.
4. Verify against acceptance criteria in specs.

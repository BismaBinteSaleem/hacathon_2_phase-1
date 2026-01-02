<!--
SYNC IMPACT REPORT
- Version change: (New) -> 1.0.0
- Modified principles: Initial creation of all principles based on Hackathon II Phase 1 requirements.
- Added sections: Core Principles, Governance.
- Removed sections: None.
- Templates requiring updates: ✅ None (Templates are generic).
- Follow-up TODOs: None.
-->
# Phase 1 Hackathon II: In-Memory Python Console Todo App Constitution

## Core Principles

### I. Tech Stack & Environment
**Python 3.12+ with built-in features only.**
External packages are strictly forbidden. The application must run in a standard Python environment without `pip install`. This ensures portability and relies solely on the standard library.

### II. Data Structure & Storage
**In-memory global storage with specific schema.**
Data must be stored in a global list `tasks = []`. Each task is a dictionary: `{"id": int, "title": str, "description": str, "completed": bool}`. Task IDs must auto-increment starting from 1. Data is ephemeral and lost on exit; no file system or database usage is allowed.

### III. Core Functionality & Loop
**Interactive command loop with mandatory commands.**
The main loop must support: `add`, `list`, `update`, `delete`, `complete`, `exit`. The `update` command must allow modifying title and/or description using the Task ID. All operations requiring item selection must reference the Task ID.

### IV. Code Quality & Style
**Clean, readable, beginner-friendly code.**
Code must be written for clarity and ease of understanding. Avoid complex abstractions or "clever" one-liners. Variable names should be descriptive.

### V. User Experience
**Friendly, clear, and robust interactions.**
User messages must be friendly (e.g., "Task added! ✓"). Error handling must be graceful, catching invalid inputs (e.g., non-integer IDs) and displaying helpful messages like "Task not found!" instead of crashing.

## Governance

### Amendment Process
Amendments to this constitution require a version bump. 
- **MAJOR**: Changes to the Tech Stack or Data Structure principles.
- **MINOR**: Additions to Functionality or UX guidelines.
- **PATCH**: Clarifications or non-functional refinements.

### Compliance
All code contributions must be reviewed against these principles. Any use of external libraries or persistent storage constitutes a violation.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
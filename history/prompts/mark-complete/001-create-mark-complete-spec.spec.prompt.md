---
id: 001
title: Create Mark as Complete Specification
stage: spec
date: 2026-01-01
surface: agent
model: gemini-2.0-flash
feature: mark-complete
branch: mark-complete
user: user
command: /sp.specify
labels: ["spec", "mark-complete", "hackathon-ii"]
links:
  spec: specs/features/mark-complete.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/features/mark-complete.md
tests:
  - null
---

## Prompt

Follow AGENTS.md and constitution from .specify/memory/constitution.md.

Use /sp.specify to create a spec for Mark as Complete feature.

File path: specs/features/mark-complete.md

User Story:
As a user, I want to mark a task complete so I can track progress.

Acceptance Criteria:
- User inputs: complete ID (e.g., complete 1)
- Toggle completed status:
  False → True or True → False
- Show message:
  "Task ID:1 marked as completed! ✓"
  or
  "Task ID:1 marked as incomplete!"
- If ID is invalid, show:
  "Task not found!"

Output only the spec.md content.

## Response snapshot

Created the specification for the "Mark as Complete" feature in `specs/features/mark-complete.md`. The spec defines a toggle behavior for task completion, specific success/error messages, and functional requirements aligned with the project constitution.

## Outcome

- ✅ Impact: Defined the interaction model for task completion and state toggling.
- 🧪 Tests: No automated tests run; logic follows provided acceptance criteria.
- 📁 Files: Created `specs/features/mark-complete.md`.
- 🔁 Next prompts: Use `/sp.plan` to plan the implementation of this toggle logic.
- 🧠 Reflection: Using a toggle instead of a one-way "complete" action provides better UX for error recovery, as noted in the spec.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): null
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null

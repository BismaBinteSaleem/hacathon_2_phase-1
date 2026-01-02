---
id: 001
title: Create Add Task Spec
stage: spec
date: 2026-01-01
surface: agent
model: gemini-2.0-flash-exp
feature: add-task
branch: main
user: user
command: /sp.specify
labels: [spec, add-task]
links:
  spec: specs/features/add-task.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/features/add-task.md
tests:
 - null
---

## Prompt

Use /sp.specify to create a spec for Add Task feature in specs/features/add-task.md.

User Story: As a user, I want to add a new task so I can track what to do.

Acceptance Criteria:
- User inputs: add "Title" "Description" (description optional).
- Add to global tasks list with new ID, title, description, completed=False.
- Show message: "Task 'Title' added successfully! (ID: X)".
- Title required (1-200 chars), if missing show error.
- ID auto-increments.

Output only the spec.md content.

## Response snapshot

Created spec file at `specs/features/add-task.md`.

## Outcome

- ✅ Impact: Created feature specification for Add Task.
- 🧪 Tests: None run.
- 📁 Files: Created specs/features/add-task.md
- 🔁 Next prompts: Implement the feature.
- 🧠 Reflection: Followed user constraint to output spec content and created PHR as per constitution.

## Evaluation notes (flywheel)

- Failure modes observed: None.
- Graders run and results (PASS/FAIL): PASS.
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null

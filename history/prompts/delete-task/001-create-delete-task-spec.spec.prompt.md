---
id: 001
title: Create Delete Task Spec
stage: spec
date: 2026-01-01
surface: agent
model: gemini-2.0-flash
feature: delete-task
branch: delete-task
user: hp
command: /sp.specify
labels: ["spec", "delete-task"]
links:
  spec: specs/features/delete-task.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/features/delete-task.md
tests:
 - none
---

## Prompt

Follow AGENTS.md and constitution from .specify/memory/constitution.md.

Use /sp.specify to create a spec for Delete Task feature.

File path: specs/features/delete-task.md

User Story:
As a user, I want to delete a task so I can remove it.

Acceptance Criteria:
- User inputs: delete ID (e.g., delete 1)
- Remove task from the global task list.
- Show message:
  "Task ID:1 deleted successfully!"
- If ID is invalid, show:
  "Task not found!"

Output only the spec.md content.

## Response snapshot

I have created the feature specification for 'Delete Task' at `specs/features/delete-task.md` following the project's SDD guidelines and the provided template.

## Outcome

- ✅ Impact: Feature specification created for Delete Task.
- 🧪 Tests: none
- 📁 Files: specs/features/delete-task.md
- 🔁 Next prompts: Plan and implement the delete task feature.
- 🧠 Reflection: Followed the SDD workflow and constitution strictly.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null

---
id: 001
title: Create Update Task Spec
stage: spec
date: 2026-01-01
surface: agent
model: gemini-2.0-flash
feature: update-task
branch: update-task
user: hp
command: /sp.specify
labels: ["spec", "update-task"]
links:
  spec: specs/features/update-task.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/features/update-task.md
tests:
 - none
---

## Prompt

Follow AGENTS.md and constitution from .specify/memory/constitution.md.

Use /sp.specify to create a spec for Update Task feature.

File path: specs/features/update-task.md

User Story:
As a user, I want to update a task so I can change details.

Acceptance Criteria:
- User inputs:
  update ID "New Title" "New Description"
- Title and description are optional.
- Update only provided fields.
- Show message:
  "Task ID:1 updated successfully!"
- If no updates provided, show:
  "No updates provided."
- If ID is invalid, show:
  "Task not found!"

Output only the spec.md content.

## Response snapshot

I have created the feature specification for 'Update Task' at `specs/features/update-task.md` following the project's SDD guidelines and the provided template.

## Outcome

- ✅ Impact: Feature specification created.
- 🧪 Tests: none
- 📁 Files: specs/features/update-task.md
- 🔁 Next prompts: Plan and implement the update task feature.
- 🧠 Reflection: Spec follows the template and constitution strictly.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null

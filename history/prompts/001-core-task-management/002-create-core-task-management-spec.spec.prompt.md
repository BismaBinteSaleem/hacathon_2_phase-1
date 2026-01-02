---
id: 002
title: Create Core Task Management Spec
stage: spec
date: 2026-01-01
surface: agent
model: Gemini
feature: 001-core-task-management
branch: 001-core-task-management
user: User
command: /sp.specify
labels: ["spec", "task-management"]
links:
  spec: specs/001-core-task-management/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-core-task-management/spec.md
  - specs/001-core-task-management/checklists/requirements.md
tests:
  null
---

## Prompt

Follow AGENTS.md and constitution from .specify/memory/constitution.md.

Use /sp.specify to create a spec for [FEATURE NAME] in specs/features/[feature-slug].md.

User Story: [SHORT STORY]

Acceptance Criteria:
- [CRITERIA 1]
- [CRITERIA 2]
- etc.

Do not generate code yet – only the spec file content.

## Response snapshot

Initialised feature branch 001-core-task-management and created specification in specs/001-core-task-management/spec.md covering core task CRUD operations and in-memory storage.

## Outcome

- ✅ Impact: Defined core application functionality and acceptance criteria.
- 🧪 Tests: n/a
- 📁 Files: Created spec.md and requirements checklist.
- 🔁 Next prompts: /sp.plan
- 🧠 Reflection: Successfully navigated script compatibility issues with Join-Path in PS 5.1.

## Evaluation notes (flywheel)

- Failure modes observed: PowerShell 5.1 Join-Path only accepts 2 arguments, causing script failure.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): default
- Next experiment (smallest change to try): none

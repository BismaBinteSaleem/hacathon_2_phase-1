---
id: 001
title: Create Hackathon II Constitution
stage: constitution
date: 2026-01-01
surface: agent
model: Gemini
feature: none
branch: master
user: User
command: /sp.constitution
labels: ["governance", "setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  null
---

## Prompt

/sp.constitution create a constitution for Phase 1 of Hackathon II: 
In-Memory Python Console Todo App.

Principles:
- Use only Python 3.12+ with built-in features only (no external packages).
- Store tasks in a global list: 
  tasks = []
  where each task is a dictionary:
  {"id": int, "title": str, "description": str, "completed": bool}
- Auto-increment Task ID starting from 1.
- Clean, readable, beginner-friendly Python code.
- Friendly user messages (e.g., "Task added! ✓").
- No file system or database usage (in-memory only; data lost on exit).
- Main command loop must support:
  add, list, update, delete, complete, exit.
- Update command should modify title and/or description using Task ID.
- Handle errors gracefully (e.g., invalid ID → "Task not found!").
- Every operation must reference Task ID as defined in the specs.

## Response snapshot

Created constitution for Hackathon II Phase 1 with principles: Python 3.12+, In-memory, Global list, Command loop.

## Outcome

- ✅ Impact: Established project governance and technical constraints.
- 🧪 Tests: n/a
- 📁 Files: Updated constitution.md
- 🔁 Next prompts: Proceed with /sp.plan or /sp.specify
- 🧠 Reflection: Standard setup flow.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): default
- Next experiment (smallest change to try): none

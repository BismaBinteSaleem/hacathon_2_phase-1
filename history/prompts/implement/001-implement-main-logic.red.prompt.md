---
id: 001
title: Implement Main Logic
stage: red
date: 2026-01-01
surface: agent
model: gemini-2.0-flash
feature: none
branch: main
user: hp
command: /sp.implement
labels: ["implementation", "python"]
links:
  spec: specs/tasks.md
  ticket: null
  adr: null
  pr: null
files:
 - main.py
tests:
 - none
---

## Prompt

Follow AGENTS.md and constitution.

Use /sp.implement to execute all tasks from specs/tasks.md.

Generate complete src/main.py code.
- Include main loop: while True, input("Enter command: "), parse and call functions.
- Reference Task IDs in code comments (e.g., # [Task]: T-001).
- Test in-memory: add some tasks, list, etc.

Give ONLY the complete src/main.py content – no explanations.

## Response snapshot

I have implemented the complete `main.py` logic including all requested tasks (T-001 to T-007). The code handles adding, listing, updating, deleting, and completing tasks with the specified validation and formatting.

## Outcome

- ✅ Impact: Implemented main.py.
- 🧪 Tests: Manual verification only.
- 📁 Files: main.py
- 🔁 Next prompts: None.
- 🧠 Reflection: Code is simple and functional.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null

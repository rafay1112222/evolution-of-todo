---
id: 001
title: Console Todo Feature Specification
stage: spec
date: 2026-01-02
surface: agent
model: claude-opus-4-5-20251101
feature: 1-console-todo
branch: 1-console-todo
user: canon
command: /sp.specify
labels: ["spec", "phase-i", "console-todo", "python", "in-memory"]
links:
  spec: specs/1-console-todo/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/1-console-todo/spec.md
  - specs/1-console-todo/checklists/requirements.md
tests:
  - N/A
---

## Prompt

In-Memory Python Console Todo App (Phase I)

Target audience:
Hackathon judges evaluating agentic, spec-driven development.

Objective:
Specify a Python console-based Todo application that stores tasks in memory and demonstrates clean, deterministic behavior.

Success criteria:
- Implements 5 features: Add, View, Update, Delete, Mark Complete
- Runs fully in memory (no files, no DB)
- Clear CLI interaction
- Clean Python project structure
- Fully implementable by AI without manual coding

Constraints:
- Python 3.13+
- Console-only (CLI)
- In-memory data structures only
- Environment: UV
- Agentic workflow: spec → plan → tasks → implementation (Claude Code only)

Not building:
- Persistence
- Web/GUI interface
- Advanced features (priority, due dates, users)
- External services

## Response snapshot

Created feature specification for In-Memory Console Todo Application:

**Branch**: `1-console-todo`
**Spec File**: `specs/1-console-todo/spec.md`

**5 User Stories (P1-P3)**:
1. Add Todo (P1) - Create new todos with descriptions
2. View Todos (P1) - Display all todos with ID, description, status
3. Mark Complete (P2) - Change todo status to complete
4. Update Todo (P3) - Modify todo descriptions
5. Delete Todo (P3) - Remove todos from list

**12 Functional Requirements** covering:
- Text-based menu interface
- In-memory storage only
- Sequential ID assignment
- Completion status tracking
- Error handling for invalid operations
- Clean exit behavior

**7 Success Criteria** - All measurable and technology-agnostic

**Quality Checklist**: All items passed - ready for `/sp.plan`

## Outcome

- Impact: Feature specification created for Phase I console todo application
- Tests: N/A (specification document)
- Files: spec.md and requirements.md checklist created
- Next prompts: /sp.plan to create implementation plan
- Reflection: Clean specification with no clarifications needed due to clear user input

## Evaluation notes (flywheel)

- Failure modes observed: None - PowerShell script unavailable, manual branch creation succeeded
- Graders run and results (PASS/FAIL): Quality checklist PASS (all items validated)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Validate spec against plan generation

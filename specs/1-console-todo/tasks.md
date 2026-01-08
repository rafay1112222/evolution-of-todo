# Tasks: In-Memory Console Todo Application

**Input**: Design documents from `/specs/1-console-todo/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/cli-interface.md

**Tests**: Tests are OPTIONAL for this feature. Manual CLI testing will validate acceptance criteria.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below follow plan.md structure

---

## Phase 1: Setup

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure: src/, src/cli/, src/models/, src/services/, tests/
- [x] T002 Create pyproject.toml with Python 3.13+ requirement and package configuration
- [x] T003 [P] Create __init__.py files in src/, src/cli/, src/models/, src/services/, tests/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Implement Todo dataclass with validation in src/models/todo.py
- [x] T005 Implement TodoService class with in-memory storage in src/services/todo_service.py
- [x] T006 [P] Create base menu display function in src/cli/menu.py
- [x] T007 [P] Create main.py entry point with application loop skeleton in src/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add Todo (Priority: P1)

**Goal**: Allow users to add new todos with descriptions

**Independent Test**: Run app, select "Add Todo", enter description, verify ID assigned and confirmation shown

### Implementation for User Story 1

- [x] T008 [US1] Implement add_todo(description) method in src/services/todo_service.py
- [x] T009 [US1] Implement handle_add_todo() CLI function in src/cli/menu.py
- [x] T010 [US1] Add menu option 1 handler in src/main.py to call handle_add_todo()
- [x] T011 [US1] Add empty description validation with error message in src/cli/menu.py

**Checkpoint**: User Story 1 complete - users can add todos

---

## Phase 4: User Story 2 - View Todos (Priority: P1)

**Goal**: Allow users to view all todos with ID, status, and description

**Independent Test**: Add todos, select "View Todos", verify formatted list displays with status

### Implementation for User Story 2

- [x] T012 [US2] Implement get_all_todos() method in src/services/todo_service.py
- [x] T013 [US2] Implement format_todo_list() display function in src/cli/menu.py
- [x] T014 [US2] Implement handle_view_todos() CLI function in src/cli/menu.py
- [x] T015 [US2] Add menu option 2 handler in src/main.py to call handle_view_todos()
- [x] T016 [US2] Add empty list message handling in src/cli/menu.py

**Checkpoint**: User Stories 1 AND 2 complete - users can add and view todos

---

## Phase 5: User Story 3 - Mark Todo Complete (Priority: P2)

**Goal**: Allow users to mark a todo as complete by ID

**Independent Test**: Add todo, mark complete by ID, view todos to verify status changed

### Implementation for User Story 3

- [x] T017 [US3] Implement mark_complete(id) method in src/services/todo_service.py
- [x] T018 [US3] Implement handle_mark_complete() CLI function in src/cli/menu.py
- [x] T019 [US3] Add menu option 5 handler in src/main.py to call handle_mark_complete()
- [x] T020 [US3] Add "already complete" message handling in src/cli/menu.py
- [x] T021 [US3] Add "todo not found" error handling in src/cli/menu.py

**Checkpoint**: User Stories 1, 2, AND 3 complete - MVP achieved

---

## Phase 6: User Story 4 - Update Todo (Priority: P3)

**Goal**: Allow users to update a todo's description by ID

**Independent Test**: Add todo, update description, view todos to verify change

### Implementation for User Story 4

- [x] T022 [US4] Implement update_todo(id, description) method in src/services/todo_service.py
- [x] T023 [US4] Implement handle_update_todo() CLI function in src/cli/menu.py
- [x] T024 [US4] Add menu option 3 handler in src/main.py to call handle_update_todo()
- [x] T025 [US4] Add empty description and not found error handling in src/cli/menu.py

**Checkpoint**: User Stories 1-4 complete

---

## Phase 7: User Story 5 - Delete Todo (Priority: P3)

**Goal**: Allow users to delete a todo by ID

**Independent Test**: Add todo, delete by ID, view todos to verify removal

### Implementation for User Story 5

- [x] T026 [US5] Implement delete_todo(id) method in src/services/todo_service.py
- [x] T027 [US5] Implement handle_delete_todo() CLI function in src/cli/menu.py
- [x] T028 [US5] Add menu option 4 handler in src/main.py to call handle_delete_todo()
- [x] T029 [US5] Add "todo not found" error handling in src/cli/menu.py

**Checkpoint**: All 5 user stories complete

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Exit handling, input validation, signal handling

- [x] T030 Implement handle_exit() with goodbye message in src/cli/menu.py
- [x] T031 Add menu option 6 handler in src/main.py to call handle_exit()
- [x] T032 Add invalid menu choice handling in src/main.py
- [x] T033 Add ID input validation (non-numeric input) in src/cli/menu.py
- [x] T034 Add Ctrl+C signal handling for graceful exit in src/main.py
- [x] T035 Add startup welcome message in src/main.py
- [x] T036 Run manual CLI validation against quickstart.md checklist

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - US1 (Add) and US2 (View) can run in parallel after Foundational
  - US3 (Mark Complete), US4 (Update), US5 (Delete) depend on US1 for testing
- **Polish (Phase 8)**: Can start after US1 and US2 complete

### User Story Dependencies

| Story | Can Start After | Required For Testing |
|-------|-----------------|----------------------|
| US1 (Add) | Foundational | None |
| US2 (View) | Foundational | US1 (need todos to view) |
| US3 (Mark Complete) | Foundational | US1 + US2 |
| US4 (Update) | Foundational | US1 + US2 |
| US5 (Delete) | Foundational | US1 + US2 |

### Parallel Opportunities

Within each phase, tasks marked [P] can run in parallel:

**Phase 1 (Setup)**:
- T001, T002, T003 can run in parallel

**Phase 2 (Foundational)**:
- T004, T005 must be sequential (T005 depends on T004)
- T006, T007 can run in parallel with each other
- T006, T007 can start after T004 complete

---

## Parallel Example: Foundational Phase

```bash
# Sequential: Model before Service
Task T004: "Implement Todo dataclass in src/models/todo.py"

# Then service uses model
Task T005: "Implement TodoService in src/services/todo_service.py"

# Parallel: Menu and Main skeleton (after T004)
Task T006: "Create base menu display function in src/cli/menu.py"
Task T007: "Create main.py entry point in src/main.py"
```

---

## Implementation Strategy

### MVP First (User Stories 1-3)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add)
4. Complete Phase 4: User Story 2 (View)
5. **STOP and VALIDATE**: Test Add + View independently
6. Complete Phase 5: User Story 3 (Mark Complete)
7. **MVP COMPLETE**: Add, View, Mark Complete working

### Full Feature Delivery

1. Continue with Phase 6: User Story 4 (Update)
2. Continue with Phase 7: User Story 5 (Delete)
3. Complete Phase 8: Polish
4. Run full manual validation

### Task Summary

| Phase | Tasks | Purpose |
|-------|-------|---------|
| 1. Setup | T001-T003 | Project structure |
| 2. Foundational | T004-T007 | Core infrastructure |
| 3. US1 (Add) | T008-T011 | Add todo capability |
| 4. US2 (View) | T012-T016 | View todos capability |
| 5. US3 (Complete) | T017-T021 | Mark complete capability |
| 6. US4 (Update) | T022-T025 | Update todo capability |
| 7. US5 (Delete) | T026-T029 | Delete todo capability |
| 8. Polish | T030-T036 | Exit, validation, signals |

**Total Tasks**: 36
**MVP Tasks**: T001-T021 (21 tasks)

---

## Notes

- [P] tasks = different files, no dependencies on incomplete tasks
- [Story] label maps task to specific user story for traceability
- Each user story is independently testable after completion
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Tests are OPTIONAL - manual CLI testing per quickstart.md checklist

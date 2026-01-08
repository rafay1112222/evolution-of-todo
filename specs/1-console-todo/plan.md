# Implementation Plan: In-Memory Console Todo Application

**Branch**: `1-console-todo` | **Date**: 2026-01-02 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/1-console-todo/spec.md`

## Summary

Build a Python console-based todo application that stores tasks in memory and
demonstrates clean, deterministic behavior. The application provides 5 core
features (Add, View, Update, Delete, Mark Complete) through a menu-driven CLI
interface with no external dependencies.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory dictionary (`dict[int, Todo]`)
**Testing**: Manual CLI execution + optional pytest
**Target Platform**: Any system with Python 3.13+
**Project Type**: Single CLI application
**Performance Goals**: <1 second response per user action
**Constraints**: No databases, no file I/O, no network, no external packages
**Scale/Scope**: Single user, ~100 todos maximum

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Pre-Phase 0 Validation

| Principle | Gate | Status |
|-----------|------|--------|
| I. Spec-First Development | Spec exists with testable criteria | PASS |
| II. Incremental Evolution | N/A (Phase I - no prior phase) | PASS |
| III. Simplicity Before Scale | No external dependencies planned | PASS |
| IV. Deterministic Behavior | All operations produce consistent results | PASS |
| V. AI-Assisted Development | Following spec strictly, no improvisation | PASS |

### Post-Phase 1 Validation

| Principle | Gate | Status |
|-----------|------|--------|
| I. Spec-First Development | Plan derived from spec | PASS |
| II. Incremental Evolution | N/A (Phase I) | PASS |
| III. Simplicity Before Scale | Single file structure, no abstractions | PASS |
| IV. Deterministic Behavior | Sequential IDs, predictable state | PASS |
| V. AI-Assisted Development | Plan follows spec exactly | PASS |

**All gates passed. No violations to justify.**

## Project Structure

### Documentation (this feature)

```text
specs/1-console-todo/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 output - design decisions
├── data-model.md        # Phase 1 output - entity definitions
├── quickstart.md        # Phase 1 output - usage guide
├── contracts/
│   └── cli-interface.md # CLI input/output contract
├── checklists/
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── main.py              # Entry point, application loop
├── cli/
│   ├── __init__.py
│   └── menu.py          # Menu display and input handling
├── models/
│   ├── __init__.py
│   └── todo.py          # Todo dataclass
└── services/
    ├── __init__.py
    └── todo_service.py  # Business logic + in-memory store

tests/
├── __init__.py
├── test_todo.py         # Todo model tests
└── test_todo_service.py # Service layer tests
```

**Structure Decision**: Single project structure selected as this is a console
application with no frontend/backend separation needed. Clear separation of
concerns: CLI → Service → Model.

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                         main.py                              │
│                    (Application Entry)                       │
│                           │                                  │
│                           ▼                                  │
│  ┌────────────────────────────────────────────────────────┐ │
│  │                    CLI Layer                            │ │
│  │                    menu.py                              │ │
│  │  - Display menu                                         │ │
│  │  - Read user input                                      │ │
│  │  - Format output                                        │ │
│  │  - Handle invalid input                                 │ │
│  └────────────────────────────────────────────────────────┘ │
│                           │                                  │
│                           ▼                                  │
│  ┌────────────────────────────────────────────────────────┐ │
│  │                 Application Layer                       │ │
│  │                todo_service.py                          │ │
│  │  - TodoService class                                    │ │
│  │  - add_todo(description) → Todo                         │ │
│  │  - get_all_todos() → list[Todo]                         │ │
│  │  - update_todo(id, description) → Todo | None           │ │
│  │  - delete_todo(id) → bool                               │ │
│  │  - mark_complete(id) → Todo | None                      │ │
│  └────────────────────────────────────────────────────────┘ │
│                           │                                  │
│                           ▼                                  │
│  ┌────────────────────────────────────────────────────────┐ │
│  │                    Data Layer                           │ │
│  │           todo.py + in-memory dict                      │ │
│  │  - Todo dataclass (id, description, completed)          │ │
│  │  - _todos: dict[int, Todo]                              │ │
│  │  - _next_id: int                                        │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

## Key Design Decisions

| Decision | Choice | Rationale | Reference |
|----------|--------|-----------|-----------|
| Data Structure | `dict[int, Todo]` | O(1) lookup by ID | [research.md](research.md) |
| UI Approach | Menu-driven | Simple, discoverable | [research.md](research.md) |
| ID Generation | Auto-increment, never reuse | Deterministic | [research.md](research.md) |
| State Management | Single TodoService class | No global state | [research.md](research.md) |
| Project Structure | Single package | Simplicity Before Scale | Constitution |

## Implementation Approach

### Phase 1: Setup (Tasks T001-T003)
- Create project structure
- Initialize Python package with `pyproject.toml`
- Configure uv environment

### Phase 2: Foundational (Tasks T004-T006)
- Implement Todo dataclass
- Implement TodoService with in-memory storage
- Add validation and error handling

### Phase 3-7: User Stories (Tasks T007-T016)
- Implement each user story independently
- CLI layer connects to service layer
- Each story testable in isolation

### Phase 8: Polish (Tasks T017-T019)
- Signal handling (Ctrl+C)
- Final integration testing
- Documentation updates

## Testing Strategy

### Manual CLI Testing
1. Run application with `python -m src.main`
2. Execute each acceptance scenario from spec
3. Verify output matches contracts/cli-interface.md
4. Document results in quickstart.md checklist

### Automated Testing (Optional)
- pytest for unit tests
- Test Todo model validation
- Test TodoService operations
- Test edge cases (empty description, invalid ID)

## Complexity Tracking

> **No constitution violations. No complexity justification required.**

All decisions align with Simplicity Before Scale:
- No external dependencies
- No over-abstraction
- Minimal file structure
- Direct, straightforward implementation

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Python 3.13 not installed | Cannot run | Document prerequisite, use uv for env |
| Large descriptions slow display | Poor UX | Truncate at 500 chars per spec |
| User confusion with menu | Support burden | Clear menu labels, error messages |

## Next Steps

1. Run `/sp.tasks` to generate implementation task list
2. Run `/sp.implement` to execute tasks
3. Validate against acceptance criteria in spec
4. Create PHR and consider ADR if significant decisions arise

## References

- [Specification](spec.md) - Feature requirements
- [Research](research.md) - Design decision rationale
- [Data Model](data-model.md) - Entity definitions
- [CLI Contract](contracts/cli-interface.md) - Input/output formats
- [Quickstart](quickstart.md) - Usage guide
- [Constitution](../../.specify/memory/constitution.md) - Core principles

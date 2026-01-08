# Research: In-Memory Console Todo Application

**Feature**: 1-console-todo
**Date**: 2026-01-02
**Status**: Complete

## Overview

This document captures design decisions and their rationale for the Phase I
in-memory console todo application. All decisions align with the Constitution's
Simplicity Before Scale and Deterministic Behavior principles.

## Decision 1: In-Memory Data Structure

**Decision**: Use a Python dictionary (`dict[int, Todo]`) keyed by todo ID.

**Rationale**:
- O(1) lookup by ID for all operations (view, update, delete, mark complete)
- O(n) iteration for listing all todos (acceptable for in-memory use case)
- Simple implementation with no external dependencies
- Dictionary preserves insertion order in Python 3.7+ (guaranteed in 3.13+)

**Alternatives Considered**:

| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| List of Todo objects | Simple iteration | O(n) lookup by ID | Slower lookups for all ID-based operations |
| OrderedDict | Explicit ordering | Unnecessary in Python 3.7+ | Dict already maintains order |
| Named tuple + list | Immutable todos | Complex update logic | Over-engineering for Phase I |

## Decision 2: Command Handling Approach

**Decision**: Menu-driven interaction with numbered options.

**Rationale**:
- Clear, discoverable interface for users
- Predictable input format (single character/number selection)
- Simple validation (check if input matches menu option)
- Aligns with FR-001 requiring text-based menu

**Alternatives Considered**:

| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| Command-based (e.g., `add Buy milk`) | Efficient for power users | Steeper learning curve | Constitution: Simplicity Before Scale |
| argparse CLI | Standard Python tooling | Exits after each command | Not a REPL experience |
| Interactive prompt library (rich, prompt_toolkit) | Better UX | External dependency | Constitution: No external dependencies |

## Decision 3: Identifier Generation Strategy

**Decision**: Auto-incrementing integer counter starting at 1, never reused.

**Rationale**:
- Deterministic: same sequence of adds always produces same IDs
- Simple: single integer counter, increment on add
- Aligns with FR-003: "unique, sequential integer ID starting from 1"
- Aligns with Assumption: "Todo IDs are never reused even after deletion"

**Implementation**:
```python
class TodoStore:
    def __init__(self):
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1

    def add(self, description: str) -> Todo:
        todo = Todo(id=self._next_id, description=description)
        self._todos[self._next_id] = todo
        self._next_id += 1
        return todo
```

**Alternatives Considered**:

| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| UUID | Globally unique | Overkill, not user-friendly | Simplicity; users need to type IDs |
| Reuse deleted IDs | Memory efficient | Non-deterministic behavior | Constitution: Deterministic Behavior |
| Hash of description | Content-addressable | Collisions, non-intuitive | Users expect numeric IDs |

## Decision 4: State Management Without Persistence

**Decision**: Single `TodoStore` class encapsulating all state.

**Rationale**:
- Clear boundary: all mutable state in one place
- No global variables (aligns with Constitution: "No global mutable state")
- Simple testing: create new store for each test
- Easy to extend for persistence in Phase II

**Implementation Pattern**:
```
┌─────────────────────────────────────────────────┐
│                    main.py                       │
│                                                  │
│  ┌──────────────┐     ┌──────────────────────┐  │
│  │   CLI Layer  │ ──▶ │   Application Layer  │  │
│  │  (menu.py)   │     │    (todo_service.py) │  │
│  └──────────────┘     └──────────────────────┘  │
│                              │                   │
│                              ▼                   │
│                       ┌──────────────┐          │
│                       │  Data Layer  │          │
│                       │ (todo_store.py)│         │
│                       └──────────────┘          │
└─────────────────────────────────────────────────┘
```

**Alternatives Considered**:

| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| Global list variable | Simplest | Violates constitution | "No global mutable state" |
| Singleton pattern | Single instance | Hidden dependency | Over-engineering |
| Dependency injection | Testable | Complex for Phase I | Simplicity Before Scale |

## Decision 5: Project Structure

**Decision**: Minimal single-package structure with clear separation of concerns.

**Rationale**:
- Separation: CLI (presentation) → Service (business logic) → Store (data)
- Testable: each layer can be tested independently
- Extensible: Phase II can add API layer alongside CLI
- Follows Python packaging conventions

**Structure**:
```
src/
├── __init__.py
├── main.py           # Entry point, application loop
├── cli/
│   ├── __init__.py
│   └── menu.py       # Menu display and input handling
├── models/
│   ├── __init__.py
│   └── todo.py       # Todo dataclass
└── services/
    ├── __init__.py
    └── todo_service.py  # Business logic + store

tests/
├── __init__.py
├── test_todo.py
└── test_todo_service.py
```

## Decision 6: Testing Strategy

**Decision**: Manual CLI testing against acceptance criteria (automated tests optional).

**Rationale**:
- Spec states tests are OPTIONAL unless explicitly requested
- Focus on demonstrating deterministic behavior through manual verification
- Can add pytest tests as enhancement if time permits

**Validation Approach**:
1. Run each acceptance scenario from spec manually
2. Document expected vs actual output
3. Verify deterministic behavior with repeated runs

## Technical Unknowns Resolved

All technical context items are now resolved:

| Item | Resolution |
|------|------------|
| Language/Version | Python 3.13+ |
| Primary Dependencies | None (standard library only) |
| Storage | In-memory dict |
| Testing | Manual CLI + optional pytest |
| Target Platform | Any system with Python 3.13+ |
| Project Type | Single CLI application |
| Performance Goals | <1s response per action |
| Constraints | No files, no DB, no network |
| Scale/Scope | Single user, ~100 todos max |

## References

- [Constitution](../../.specify/memory/constitution.md) - Core principles
- [Spec](spec.md) - Feature requirements

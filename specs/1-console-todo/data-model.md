# Data Model: In-Memory Console Todo Application

**Feature**: 1-console-todo
**Date**: 2026-01-02
**Status**: Complete

## Overview

This document defines the data model for the Phase I in-memory console todo
application. The model is intentionally minimal to align with the Constitution's
Simplicity Before Scale principle.

## Entities

### Todo

A task item that the user wants to track.

| Attribute | Type | Constraints | Description |
|-----------|------|-------------|-------------|
| id | int | Unique, auto-assigned, >= 1 | Sequential identifier, never reused |
| description | str | 1-500 chars, non-empty | User-provided task description |
| completed | bool | Default: False | Completion status |

**Validation Rules**:
- `id` MUST be a positive integer assigned by the system
- `description` MUST NOT be empty or whitespace-only
- `description` MUST be at most 500 characters (truncate with warning if exceeded)
- `completed` MUST be either True or False

**State Transitions**:

```
┌──────────────┐       mark_complete()       ┌──────────────┐
│  Incomplete  │ ─────────────────────────▶  │   Complete   │
│ (completed=  │                             │ (completed=  │
│    False)    │                             │    True)     │
└──────────────┘                             └──────────────┘
        │                                           │
        │ update(description)                       │ update(description)
        ▼                                           ▼
┌──────────────┐                             ┌──────────────┐
│  Incomplete  │                             │   Complete   │
│  (updated)   │                             │  (updated)   │
└──────────────┘                             └──────────────┘
```

**Note**: There is no transition from Complete back to Incomplete in Phase I.
This could be added in future phases if specified.

## Python Implementation

```python
from dataclasses import dataclass, field

@dataclass
class Todo:
    """A task item to be tracked."""
    id: int
    description: str
    completed: bool = field(default=False)

    def __post_init__(self):
        if not self.description or not self.description.strip():
            raise ValueError("Description cannot be empty")
        if len(self.description) > 500:
            self.description = self.description[:500]
        self.description = self.description.strip()
```

## Storage Model

### TodoStore

In-memory storage for todos with ID generation.

| Attribute | Type | Description |
|-----------|------|-------------|
| _todos | dict[int, Todo] | Map of ID to Todo |
| _next_id | int | Next ID to assign (starts at 1) |

**Operations**:

| Operation | Input | Output | Side Effects |
|-----------|-------|--------|--------------|
| add | description: str | Todo | Creates new todo, increments _next_id |
| get | id: int | Todo \| None | None |
| get_all | None | list[Todo] | None |
| update | id: int, description: str | Todo \| None | Updates description if found |
| delete | id: int | bool | Removes todo if found |
| mark_complete | id: int | Todo \| None | Sets completed=True if found |

**Invariants**:
- `_next_id` MUST always be greater than any existing todo ID
- `_todos` keys MUST equal corresponding `Todo.id` values
- No duplicate IDs may exist

## Error Cases

| Error Case | Trigger | Response |
|------------|---------|----------|
| TodoNotFound | get/update/delete/mark_complete with non-existent ID | Return None or False |
| EmptyDescription | add/update with empty or whitespace-only description | Raise ValueError |
| InvalidIdFormat | User enters non-integer for ID | Display error, prompt again |

## Relationships

Phase I has a single entity with no relationships. Future phases may add:
- User → Todo (one-to-many) in Phase III
- Category → Todo (one-to-many) if categories are added

## Data Lifecycle

```
1. Application Start
   └── Create empty TodoStore (_todos={}, _next_id=1)

2. Add Todo
   └── TodoStore.add(description) → Todo created with _next_id, _next_id++

3. View/Update/Delete/Complete
   └── Operations on existing todos by ID

4. Application Exit
   └── All data is lost (in-memory only)
```

## References

- [Research](research.md) - Decision rationale
- [Spec](spec.md) - Feature requirements
- [Constitution](../../.specify/memory/constitution.md) - Core principles

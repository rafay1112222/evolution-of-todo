# CLI Interface Contract: In-Memory Console Todo Application

**Feature**: 1-console-todo
**Date**: 2026-01-02
**Version**: 1.0.0

## Overview

This document defines the CLI interface contract for the Phase I console todo
application. Since this is a console application (not an API), the contract
defines the menu options, input formats, and output formats.

## Menu Structure

### Main Menu

```
===== Todo Application =====

1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Complete
6. Exit

Enter your choice (1-6):
```

## Command Contracts

### 1. Add Todo

**Input Flow**:
```
Enter your choice (1-6): 1
Enter todo description: <user_input>
```

**Success Output**:
```
Todo added successfully! ID: <id>
```

**Error Output** (empty description):
```
Error: Description cannot be empty.
```

**Constraints**:
- Description must be non-empty after trimming whitespace
- Description truncated at 500 characters with warning

---

### 2. View Todos

**Input Flow**:
```
Enter your choice (1-6): 2
```

**Success Output** (with todos):
```
===== Your Todos =====

ID  | Status      | Description
----|-------------|--------------------------------------------------
1   | [ ]         | Buy groceries
2   | [x]         | Call mom
3   | [ ]         | Finish report

Total: 3 todos (1 complete, 2 incomplete)
```

**Empty Output** (no todos):
```
No todos found. Add one using option 1.
```

**Status Legend**:
- `[ ]` = Incomplete
- `[x]` = Complete

---

### 3. Update Todo

**Input Flow**:
```
Enter your choice (1-6): 3
Enter todo ID to update: <id>
Enter new description: <new_description>
```

**Success Output**:
```
Todo <id> updated successfully!
```

**Error Output** (not found):
```
Error: Todo with ID <id> not found.
```

**Error Output** (empty description):
```
Error: Description cannot be empty.
```

**Error Output** (invalid ID):
```
Error: Please enter a valid number.
```

---

### 4. Delete Todo

**Input Flow**:
```
Enter your choice (1-6): 4
Enter todo ID to delete: <id>
```

**Success Output**:
```
Todo <id> deleted successfully!
```

**Error Output** (not found):
```
Error: Todo with ID <id> not found.
```

**Error Output** (invalid ID):
```
Error: Please enter a valid number.
```

---

### 5. Mark Complete

**Input Flow**:
```
Enter your choice (1-6): 5
Enter todo ID to mark complete: <id>
```

**Success Output**:
```
Todo <id> marked as complete!
```

**Already Complete Output**:
```
Todo <id> is already complete.
```

**Error Output** (not found):
```
Error: Todo with ID <id> not found.
```

**Error Output** (invalid ID):
```
Error: Please enter a valid number.
```

---

### 6. Exit

**Input Flow**:
```
Enter your choice (1-6): 6
```

**Output**:
```
Goodbye! Your todos have not been saved.
```

---

## Invalid Menu Selection

**Input Flow**:
```
Enter your choice (1-6): 7
```

**Output**:
```
Invalid choice. Please enter a number between 1 and 6.
```

## Startup Message

```
===== Todo Application =====
Welcome! Manage your todos with the menu below.
Note: All todos are stored in memory and will be lost when you exit.

```

## Signal Handling

**Ctrl+C (SIGINT)**:
```
^C

Interrupted. Goodbye!
```

## Input Validation Summary

| Input | Validation | Error Message |
|-------|------------|---------------|
| Menu choice | Must be 1-6 | "Invalid choice. Please enter a number between 1 and 6." |
| Todo ID | Must be positive integer | "Error: Please enter a valid number." |
| Description | Must be non-empty | "Error: Description cannot be empty." |

## References

- [Data Model](../data-model.md) - Entity definitions
- [Spec](../spec.md) - Feature requirements

# Quickstart: In-Memory Console Todo Application

**Feature**: 1-console-todo
**Date**: 2026-01-02

## Prerequisites

- Python 3.13+
- uv (Python package manager)

## Installation

```bash
# Clone the repository (if not already done)
cd /path/to/Hackathon_Two

# Create virtual environment with uv
uv venv

# Activate virtual environment
# On Linux/macOS:
source .venv/bin/activate
# On Windows:
.venv\Scripts\activate

# Install dependencies (none required for Phase I)
# uv pip install -e .
```

## Running the Application

```bash
# From repository root
python -m src.main

# Or if installed as package
todo-app
```

## Usage Example

```
===== Todo Application =====
Welcome! Manage your todos with the menu below.
Note: All todos are stored in memory and will be lost when you exit.

1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Complete
6. Exit

Enter your choice (1-6): 1
Enter todo description: Buy groceries
Todo added successfully! ID: 1

Enter your choice (1-6): 1
Enter todo description: Call mom
Todo added successfully! ID: 2

Enter your choice (1-6): 2
===== Your Todos =====

ID  | Status      | Description
----|-------------|--------------------------------------------------
1   | [ ]         | Buy groceries
2   | [ ]         | Call mom

Total: 2 todos (0 complete, 2 incomplete)

Enter your choice (1-6): 5
Enter todo ID to mark complete: 1
Todo 1 marked as complete!

Enter your choice (1-6): 2
===== Your Todos =====

ID  | Status      | Description
----|-------------|--------------------------------------------------
1   | [x]         | Buy groceries
2   | [ ]         | Call mom

Total: 2 todos (1 complete, 1 incomplete)

Enter your choice (1-6): 6
Goodbye! Your todos have not been saved.
```

## Testing (Manual)

Run through each acceptance scenario from the spec:

### 1. Add Todo
- [ ] Add a todo with valid description → See success message with ID
- [ ] Add with empty description → See error message
- [ ] Add multiple todos → Each gets unique sequential ID

### 2. View Todos
- [ ] View with no todos → See "No todos found" message
- [ ] View with multiple todos → See formatted list with ID, status, description

### 3. Mark Complete
- [ ] Mark incomplete todo → Status changes to complete
- [ ] Mark already complete todo → See "already complete" message
- [ ] Mark non-existent ID → See error message

### 4. Update Todo
- [ ] Update existing todo → Description changes
- [ ] Update non-existent ID → See error message
- [ ] Update with empty description → See error message

### 5. Delete Todo
- [ ] Delete existing todo → Todo removed from list
- [ ] Delete non-existent ID → See error message

### 6. Exit
- [ ] Select exit → See goodbye message, application ends

## Troubleshooting

### "Python not found"
Ensure Python 3.13+ is installed and in your PATH:
```bash
python --version
# Should show Python 3.13.x
```

### "No module named 'src'"
Run from the repository root directory:
```bash
cd /path/to/Hackathon_Two
python -m src.main
```

## Project Structure

```
src/
├── __init__.py
├── main.py           # Entry point
├── cli/
│   ├── __init__.py
│   └── menu.py       # Menu display and input
├── models/
│   ├── __init__.py
│   └── todo.py       # Todo dataclass
└── services/
    ├── __init__.py
    └── todo_service.py  # Business logic

tests/
├── __init__.py
├── test_todo.py
└── test_todo_service.py
```

## Next Steps

After verifying Phase I:
1. Run `/sp.tasks` to generate implementation tasks
2. Run `/sp.implement` to execute tasks
3. Validate against acceptance criteria
4. Proceed to Phase II (web application)

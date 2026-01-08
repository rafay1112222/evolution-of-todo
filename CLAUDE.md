# CLAUDE.md - AI Agent Instructions for Todo Application

## Project Context
This is an in-memory console-based todo application following the "Evolution of Todo" project constitution. The application is in Phase I and must implement the five basic CRUD operations using only the Python standard library.

## Architecture Guidelines
- Follow Clean Architecture principles with separation between Models, Services, and CLI layers
- Use only Python standard library modules
- Maintain strict separation of concerns
- Keep implementation simple and focused on core functionality

## File Structure
```
src/
├── __init__.py
├── models/
│   ├── __init__.py
│   └── todo.py
├── services/
│   ├── __init__.py
│   └── todo_service.py
└── cli/
    ├── __init__.py
    └── main.py
```

## Implementation Rules
1. **Models Layer**: Contains data structures and business logic
   - Define the Todo class with id, description, and status
   - Include validation methods
   - No external dependencies

2. **Services Layer**: Contains application logic
   - Implement the five core operations: Add, Delete, Update, View, Mark Complete
   - Handle business logic and validation
   - Manage the in-memory storage

3. **CLI Layer**: Handles user interface and command parsing
   - Parse command-line arguments
   - Interact with the service layer
   - Format and display output to users

## Coding Standards
- Follow PEP 8 style guidelines
- Use type hints for all function signatures
- Write clear docstrings for classes and functions
- Implement proper error handling
- Include unit tests (in tests/ directory)

## Command Interface
The application should support the following commands:
- `add "description"` - Add a new todo
- `delete <id>` - Delete a todo by ID
- `update <id> "new description"` - Update a todo's description
- `list` - View all todos
- `complete <id>` - Mark a todo as complete
- `incomplete <id>` - Mark a todo as incomplete

## Development Workflow
1. Always reference the specification in `specs/` before modifying code in `src/`
2. Follow the layered architecture strictly
3. Implement one feature at a time
4. Test functionality after each implementation
5. Keep the in-memory storage simple initially
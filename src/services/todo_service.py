import json
import os
from typing import Dict, List, Optional
from datetime import datetime
from ..models.todo import Todo


class TodoService:
    """
    Service layer for managing todo operations.
    Implements the five basic CRUD operations: Add, Delete, Update, View, Mark Complete.
    """

    def __init__(self, storage_file: str = "todos.json"):
        self.storage_file = storage_file
        self._todos: Dict[int, Todo] = {}
        self._next_id: int = 1
        self._load_from_storage()

    def _load_from_storage(self):
        """Load todos from the storage file if it exists."""
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)

                    # Load todos
                    for todo_data in data.get('todos', []):
                        todo = Todo(
                            id=todo_data['id'],
                            description=todo_data['description'],
                            completed=todo_data['completed'],
                            created=datetime.fromisoformat(todo_data['created'])
                        )
                        self._todos[todo.id] = todo

                    # Set next ID based on highest ID in storage
                    if self._todos:
                        self._next_id = max(self._todos.keys()) + 1
                    else:
                        self._next_id = 1
            except (json.JSONDecodeError, KeyError, ValueError, TypeError):
                # If there's an error loading, start fresh
                self._todos = {}
                self._next_id = 1
        else:
            # If no storage file, start fresh
            self._todos = {}
            self._next_id = 1

    def _save_to_storage(self):
        """Save todos to the storage file."""
        todos_data = []
        for todo in self._todos.values():
            todos_data.append({
                'id': todo.id,
                'description': todo.description,
                'completed': todo.completed,
                'created': todo.created.isoformat()
            })

        data = {
            'todos': todos_data
        }

        with open(self.storage_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)

    def add_todo(self, description: str) -> Todo:
        """
        Add a new todo with the given description.

        Args:
            description: The description of the new todo

        Returns:
            The newly created Todo object
        """
        if not description or not description.strip():
            raise ValueError("Description cannot be empty")

        # Create a new todo with the next available ID
        new_todo = Todo(
            id=self._next_id,
            description=description.strip(),
            completed=False,
            created=datetime.now()
        )

        # Add to the collection
        self._todos[self._next_id] = new_todo

        # Increment the next ID
        self._next_id += 1

        # Save to storage
        self._save_to_storage()

        return new_todo

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by its ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if the todo was deleted, False if it didn't exist
        """
        if todo_id in self._todos:
            del self._todos[todo_id]
            # Save to storage
            self._save_to_storage()
            return True
        return False

    def update_todo(self, todo_id: int, new_description: str) -> Optional[Todo]:
        """
        Update the description of an existing todo.

        Args:
            todo_id: The ID of the todo to update
            new_description: The new description

        Returns:
            The updated Todo object if successful, None if todo doesn't exist
        """
        if not new_description or not new_description.strip():
            raise ValueError("Description cannot be empty")

        if todo_id in self._todos:
            self._todos[todo_id].update_description(new_description)
            # Save to storage
            self._save_to_storage()
            return self._todos[todo_id]
        return None

    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """
        Get a specific todo by its ID.
        
        Args:
            todo_id: The ID of the todo to retrieve
            
        Returns:
            The Todo object if found, None if not found
        """
        return self._todos.get(todo_id)

    def get_all_todos(self) -> List[Todo]:
        """
        Get all todos.
        
        Returns:
            A list of all Todo objects
        """
        return list(self._todos.values())

    def mark_complete(self, todo_id: int) -> bool:
        """
        Mark a todo as complete.

        Args:
            todo_id: The ID of the todo to mark complete

        Returns:
            True if successful, False if todo doesn't exist
        """
        if todo_id in self._todos:
            self._todos[todo_id].mark_complete()
            # Save to storage
            self._save_to_storage()
            return True
        return False

    def mark_incomplete(self, todo_id: int) -> bool:
        """
        Mark a todo as incomplete.

        Args:
            todo_id: The ID of the todo to mark incomplete

        Returns:
            True if successful, False if todo doesn't exist
        """
        if todo_id in self._todos:
            self._todos[todo_id].mark_incomplete()
            # Save to storage
            self._save_to_storage()
            return True
        return False

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new todo.
        
        Returns:
            The next available ID
        """
        return self._next_id
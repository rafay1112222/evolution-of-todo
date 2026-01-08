from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Todo:
    """
    Represents a todo item with id, description, status, and creation timestamp.
    """
    id: int
    description: str
    completed: bool
    created: datetime

    def __post_init__(self):
        """
        Validate the todo after initialization.
        """
        if not self.description or not self.description.strip():
            raise ValueError("Description cannot be empty or just whitespace")
        if not isinstance(self.id, int) or self.id < 0:
            raise ValueError("ID must be a non-negative integer")

    def mark_complete(self) -> None:
        """Mark the todo as complete."""
        self.completed = True

    def mark_incomplete(self) -> None:
        """Mark the todo as incomplete."""
        self.completed = False

    def update_description(self, new_description: str) -> None:
        """Update the description of the todo."""
        if not new_description or not new_description.strip():
            raise ValueError("Description cannot be empty or just whitespace")
        self.description = new_description.strip()

    def __str__(self) -> str:
        """
        String representation of the todo for display.
        """
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}: {self.description}"
"""
TodoTask model representing a single todo item.

This module defines the TodoTask data model with properties and validation
as specified in the requirements.
"""


class TodoTask:
    """
    Represents a single todo item with properties: ID (position in list),
    description (text content), completion status (boolean).
    """

    MAX_DESCRIPTION_LENGTH = 500

    def __init__(self, task_id, description, completed=False):
        """
        Initialize a TodoTask instance.

        Args:
            task_id (int): Position in the todo list (1-indexed)
            description (str): Task description (max 500 characters)
            completed (bool): Completion status (default False)

        Raises:
            ValueError: If description exceeds 500 characters
        """
        if len(description) > self.MAX_DESCRIPTION_LENGTH:
            raise ValueError(f"Description exceeds maximum length of {self.MAX_DESCRIPTION_LENGTH} characters")

        self.id = task_id
        self.description = description
        self.completed = completed

    @classmethod
    def create_validated(cls, task_id, description, completed=False):
        """
        Create a TodoTask with validation, returning None if validation fails.

        Args:
            task_id (int): Position in the todo list (1-indexed)
            description (str): Task description (max 500 characters)
            completed (bool): Completion status (default False)

        Returns:
            TodoTask or None: Validated TodoTask instance or None if validation fails
        """
        try:
            return cls(task_id, description, completed)
        except ValueError:
            return None

    def __str__(self):
        """Return a string representation of the task."""
        status = "✓" if self.completed else " "
        return f"[{status}] {self.id}. {self.description}"

    def __repr__(self):
        """Return a detailed string representation of the task."""
        return f"TodoTask(id={self.id}, description='{self.description}', completed={self.completed})"

    def mark_completed(self):
        """Mark the task as completed."""
        self.completed = True

    def mark_incomplete(self):
        """Mark the task as incomplete."""
        self.completed = False
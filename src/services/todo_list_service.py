"""
TodoListService for managing todo tasks in memory.

This service provides functionality for adding, deleting, and viewing
todo tasks with in-memory storage only.
"""


from typing import List, Optional
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from models.todo_task import TodoTask


class TodoListService:
    """
    Service for managing a list of TodoTask items in memory.
    """

    def __init__(self, max_capacity: int = 1000):
        """
        Initialize the TodoListService.

        Args:
            max_capacity (int): Maximum number of tasks allowed (default 1000)
        """
        self.tasks: List[TodoTask] = []
        self.max_capacity = max_capacity

    def add_task(self, description: str) -> bool:
        """
        Add a new task to the todo list.

        Args:
            description (str): The task description (max 500 characters)

        Returns:
            bool: True if task was added successfully, False otherwise
        """
        # Check if we've reached maximum capacity
        if self.is_full():
            return False

        # Validate task description length
        if len(description) > TodoTask.MAX_DESCRIPTION_LENGTH:
            return False

        # Create new task with appropriate ID (1-indexed)
        task_id = len(self.tasks) + 1
        task = TodoTask.create_validated(task_id, description, completed=False)

        if task is None:
            return False

        self.tasks.append(task)
        self._update_task_ids()
        return True

    def delete_task(self, position: int) -> bool:
        """
        Delete a task by its position (1-indexed).

        Args:
            position (int): The position of the task to delete (1-indexed)

        Returns:
            bool: True if task was deleted successfully, False otherwise
        """
        # Validate position
        if position < 1 or position > len(self.tasks):
            return False

        # Remove the task (convert 1-indexed to 0-indexed)
        del self.tasks[position - 1]

        # Update all task IDs to maintain sequential numbering
        self._update_task_ids()
        return True

    def list_tasks(self) -> List[TodoTask]:
        """
        Get all tasks in the todo list.

        Returns:
            List[TodoTask]: A list of all TodoTask items
        """
        return self.tasks.copy()

    def get_task_count(self) -> int:
        """
        Get the current number of tasks.

        Returns:
            int: The number of tasks in the list
        """
        return len(self.tasks)

    def is_full(self) -> bool:
        """
        Check if the list has reached maximum capacity.

        Returns:
            bool: True if the list is full, False otherwise
        """
        return len(self.tasks) >= self.max_capacity

    def _update_task_ids(self):
        """
        Update all task IDs to maintain sequential numbering from 1 to n.
        """
        for i, task in enumerate(self.tasks):
            task.id = i + 1
"""
Unit tests for TodoTask model validation.
"""
import pytest
from src.models.todo_task import TodoTask


class TestTodoTask:
    """Test cases for the TodoTask model."""

    def test_todo_task_creation(self):
        """Test creating a TodoTask with valid parameters."""
        task = TodoTask(task_id=1, description="Test task")

        assert task.id == 1
        assert task.description == "Test task"
        assert task.completed is False

    def test_todo_task_creation_with_completed_status(self):
        """Test creating a TodoTask with completed status."""
        task = TodoTask(task_id=1, description="Test task", completed=True)

        assert task.id == 1
        assert task.description == "Test task"
        assert task.completed is True

    def test_todo_task_string_representation(self):
        """Test string representation of TodoTask."""
        task = TodoTask(task_id=1, description="Test task", completed=False)
        expected = "[ ] 1. Test task"

        assert str(task) == expected

    def test_todo_task_completed_string_representation(self):
        """Test string representation of completed TodoTask."""
        task = TodoTask(task_id=1, description="Test task", completed=True)
        expected = "[✓] 1. Test task"

        assert str(task) == expected

    def test_mark_completed(self):
        """Test marking a task as completed."""
        task = TodoTask(task_id=1, description="Test task", completed=False)
        task.mark_completed()

        assert task.completed is True

    def test_mark_incomplete(self):
        """Test marking a task as incomplete."""
        task = TodoTask(task_id=1, description="Test task", completed=True)
        task.mark_incomplete()

        assert task.completed is False
"""
Unit tests for TodoListService add_task operation.
"""
import pytest
from src.services.todo_list_service import TodoListService
from src.models.todo_task import TodoTask


class TestTodoListService:
    """Test cases for the TodoListService."""

    def test_add_task_success(self):
        """Test adding a task successfully."""
        service = TodoListService()
        result = service.add_task("Test task")

        assert result is True
        assert len(service.tasks) == 1
        assert service.tasks[0].description == "Test task"
        assert service.tasks[0].id == 1

    def test_add_task_multiple(self):
        """Test adding multiple tasks."""
        service = TodoListService()
        service.add_task("First task")
        service.add_task("Second task")

        assert len(service.tasks) == 2
        assert service.tasks[0].description == "First task"
        assert service.tasks[1].description == "Second task"
        assert service.tasks[0].id == 1
        assert service.tasks[1].id == 2

    def test_add_task_empty_description(self):
        """Test adding a task with empty description."""
        service = TodoListService()
        result = service.add_task("")

        assert result is True
        assert len(service.tasks) == 1
        assert service.tasks[0].description == ""

    def test_add_task_long_description(self):
        """Test adding a task with a long description."""
        service = TodoListService()
        long_desc = "A" * 500  # Exactly 500 characters
        result = service.add_task(long_desc)

        assert result is True
        assert len(service.tasks) == 1
        assert service.tasks[0].description == long_desc

    def test_add_task_too_long_description(self):
        """Test adding a task with description exceeding 500 characters."""
        service = TodoListService()
        too_long_desc = "A" * 501  # 501 characters, exceeding limit
        result = service.add_task(too_long_desc)

        assert result is False
        assert len(service.tasks) == 0

    def test_add_task_exceeds_capacity(self):
        """Test adding tasks that exceed the maximum capacity."""
        service = TodoListService()

        # Add 1000 tasks (maximum capacity)
        for i in range(1000):
            result = service.add_task(f"Task {i}")
            assert result is True

        # Try to add one more task
        result = service.add_task("Extra task")
        assert result is False
        assert len(service.tasks) == 1000

    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        service = TodoListService()
        service.add_task("First task")
        service.add_task("Second task")
        service.add_task("Third task")

        result = service.delete_task(2)  # Delete the second task

        assert result is True
        assert len(service.tasks) == 2
        assert service.tasks[0].description == "First task"
        assert service.tasks[1].description == "Third task"
        assert service.tasks[0].id == 1
        assert service.tasks[1].id == 2

    def test_delete_task_invalid_position(self):
        """Test deleting a task with invalid position."""
        service = TodoListService()
        service.add_task("First task")
        service.add_task("Second task")

        # Try to delete a task at an invalid position
        result = service.delete_task(5)
        assert result is False
        assert len(service.tasks) == 2

        # Try to delete a task at position 0
        result = service.delete_task(0)
        assert result is False
        assert len(service.tasks) == 2

        # Try to delete from empty list
        empty_service = TodoListService()
        result = empty_service.delete_task(1)
        assert result is False
        assert len(empty_service.tasks) == 0

    def test_delete_task_updates_ids(self):
        """Test that deleting a task updates the IDs of remaining tasks."""
        service = TodoListService()
        service.add_task("First task")
        service.add_task("Second task")
        service.add_task("Third task")
        service.add_task("Fourth task")

        # Delete the second task
        result = service.delete_task(2)
        assert result is True

        # Check that remaining tasks have sequential IDs
        assert service.tasks[0].id == 1  # First task stays at position 1
        assert service.tasks[1].id == 2  # Third task moves to position 2
        assert service.tasks[2].id == 3  # Fourth task moves to position 3

    def test_list_tasks_empty(self):
        """Test listing tasks when the list is empty."""
        service = TodoListService()
        tasks = service.list_tasks()

        assert len(tasks) == 0

    def test_list_tasks_with_items(self):
        """Test listing tasks when the list has items."""
        service = TodoListService()
        service.add_task("First task")
        service.add_task("Second task")
        service.add_task("Third task")

        tasks = service.list_tasks()

        assert len(tasks) == 3
        assert tasks[0].description == "First task"
        assert tasks[1].description == "Second task"
        assert tasks[2].description == "Third task"
        assert tasks[0].id == 1
        assert tasks[1].id == 2
        assert tasks[2].id == 3

    def test_list_tasks_returns_copy(self):
        """Test that list_tasks returns a copy, not the original list."""
        service = TodoListService()
        service.add_task("First task")

        tasks = service.list_tasks()
        # Modify the returned list
        tasks.append("Fake task")

        # Original list should not be affected
        original_tasks = service.list_tasks()
        assert len(original_tasks) == 1
        assert original_tasks[0].description == "First task"
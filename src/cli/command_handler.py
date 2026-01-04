"""
Command handler for processing user commands.

This module handles parsing and executing user commands for the todo application.
"""


class CommandHandler:
    """
    Handles user commands for the todo application.
    """

    def __init__(self, todo_service):
        """
        Initialize the command handler.

        Args:
            todo_service: The TodoListService instance to use for operations
        """
        self.todo_service = todo_service

    def handle_command(self, user_input):
        """
        Handle a user command.

        Args:
            user_input (str): The raw user input

        Returns:
            str: Response message or None if no response needed
        """
        command_parts = user_input.strip().split(' ', 1)
        command = command_parts[0].lower()

        if command == 'add':
            if len(command_parts) < 2:
                return "Error: Add command requires a task description. Usage: add <task>"
            task_description = command_parts[1]
            return self._handle_add(task_description)
        elif command == 'delete':
            if len(command_parts) < 2:
                return "Error: Delete command requires a task number. Usage: delete <number>"
            try:
                task_number = int(command_parts[1])
                return self._handle_delete(task_number)
            except ValueError:
                return "Error: Task number must be an integer. Usage: delete <number>"
        elif command in ['list', 'view']:
            return self._handle_list()
        else:
            return f"Unknown command: {command}. Type 'help' for available commands."

    def _handle_add(self, task_description):
        """
        Handle the add command.

        Args:
            task_description (str): The task to add

        Returns:
            str: Response message
        """
        success = self.todo_service.add_task(task_description)
        if success:
            return f"Task added: {task_description}"
        else:
            # Check if it's because the description is too long
            if len(task_description) > 500:
                return "Error: Task description exceeds 500 character limit"
            # Check if it's because the list is full
            elif self.todo_service.is_full():
                return "Error: Maximum task limit (1000) reached"
            else:
                return "Error: Could not add task"

    def _handle_delete(self, task_number):
        """
        Handle the delete command.

        Args:
            task_number (int): The task number to delete

        Returns:
            str: Response message
        """
        success = self.todo_service.delete_task(task_number)
        if success:
            return f"Task {task_number} deleted"
        else:
            return f"Error: Task {task_number} does not exist"

    def _handle_list(self):
        """
        Handle the list/view command.

        Returns:
            str: Response message with the task list
        """
        tasks = self.todo_service.list_tasks()
        if not tasks:
            return "No tasks in your list"

        task_list = []
        for task in tasks:
            task_list.append(str(task))

        return "\n".join(task_list)
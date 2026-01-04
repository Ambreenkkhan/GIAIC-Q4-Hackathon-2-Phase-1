#!/usr/bin/env python3
"""
Main entry point for the In-Memory Todo Console Application.

This application allows users to manage todo tasks in memory through
a console-based interface.
"""

from cli.command_handler import CommandHandler
from services.todo_list_service import TodoListService


def main():
    """Main application entry point."""
    print("Welcome to the In-Memory Todo Console Application!")
    print("Available commands: add, delete, list, view, quit")
    print("Type 'help' for more information on commands.")

    # Initialize the todo list service
    todo_service = TodoListService()

    # Initialize the command handler
    command_handler = CommandHandler(todo_service)

    # Main application loop
    while True:
        try:
            user_input = input("\n> ").strip()
            if not user_input:
                continue

            command = user_input.split()
            cmd_type = command[0].lower()

            if cmd_type == 'quit' or cmd_type == 'exit':
                print("Goodbye!")
                break
            elif cmd_type == 'help':
                print_help()
            else:
                result = command_handler.handle_command(user_input)
                if result:
                    print(result)
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break


def print_help():
    """Print help information for available commands."""
    print("\nAvailable commands:")
    print("  add <task>          - Add a new todo task")
    print("  delete <number>     - Delete a task by its number")
    print("  list or view        - Show all tasks")
    print("  quit or exit        - Exit the application")
    print("  help                - Show this help message")


if __name__ == "__main__":
    main()
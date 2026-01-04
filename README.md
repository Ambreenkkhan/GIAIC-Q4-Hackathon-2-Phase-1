# In-Memory Todo Console Application

A command-line Todo application that runs entirely in memory. This application allows users to add, delete, and view todo tasks with no persistence.

## Features
- Add new todo tasks
- Delete existing tasks by position
- View all current tasks
- In-memory storage (no persistence)
- Console-based interface

## Usage
Run the application with Python:
```
python src/main.py
```

Then use the following commands:
- `add [task description]` - Add a new task
- `delete [task number]` - Delete a task by its position
- `list` or `view` - View all tasks

## Architecture
- **Models**: src/models/ - Data models (TodoTask)
- **Services**: src/services/ - Business logic (TodoListService)
- **CLI**: src/cli/ - Command handling
- **Main**: src/main.py - Application entry point

## Development
This project follows spec-driven development principles with clear separation of concerns.
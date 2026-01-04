# Quickstart: In-Memory Todo Console Application

## Getting Started

### Prerequisites
- Python 3.8 or higher
- No external dependencies required

### Running the Application
1. Navigate to the project directory
2. Execute: `python src/main.py`
3. The console application will start and display available commands

### Basic Usage
- **Add a task**: Enter `add [your task description]`
  Example: `add Buy groceries`
- **Delete a task**: Enter `delete [task number]`
  Example: `delete 1` (removes the first task)
- **View tasks**: Enter `list` or `view`
  Example: `list` (displays all current tasks)

### Example Session
```
> add Buy groceries
Task added: Buy groceries
> add Call mom
Task added: Call mom
> list
1. [ ] Buy groceries
2. [ ] Call mom
> delete 1
Task deleted: Buy groceries
> list
1. [ ] Call mom
>
```

## Development Setup
1. Clone the repository
2. Navigate to the project directory
3. Run the application with `python src/main.py`

## Testing
Run the test suite with:
```
pytest tests/
```

## Architecture Overview
- **src/models/todo_task.py**: Defines the TodoTask data model
- **src/services/todo_list_service.py**: Implements business logic and in-memory storage
- **src/cli/command_handler.py**: Parses and handles user commands
- **src/main.py**: Application entry point and main loop
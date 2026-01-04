# Data Model: In-Memory Todo Console Application

## TodoTask Entity

### Properties
- **id**: integer (1-indexed position in the todo list)
- **description**: string (task description, max 500 characters)
- **completed**: boolean (completion status, default false)

### Validation Rules
- Description length must not exceed 500 characters
- ID must be a positive integer (1-indexed)
- Completed status defaults to false when creating new tasks

### Operations
- Create: Initialize with description and default completed status
- Update: Modify completion status
- Read: Access all properties
- Validate: Check description length constraints

## TodoList Collection

### Properties
- **tasks**: List of TodoTask entities
- **max_capacity**: Integer (maximum number of tasks, default 1000)

### Operations
- **add_task**: Add a new TodoTask to the end of the list
- **delete_task**: Remove a TodoTask by its position (1-indexed)
- **list_tasks**: Retrieve all TodoTask entities for display
- **get_task_count**: Return the current number of tasks
- **is_full**: Check if the list has reached maximum capacity

### Constraints
- Maximum capacity of 1000 tasks
- Position-based access (1-indexed for user interaction)
- In-memory storage only (no persistence)

## Relationships
- TodoList contains multiple TodoTask entities
- Each TodoTask has a position within the TodoList
- TodoList manages the lifecycle of TodoTask entities
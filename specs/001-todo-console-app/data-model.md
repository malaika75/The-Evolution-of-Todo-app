# Data Model: In-Memory Todo Console Application

## Task Entity

### Attributes
- **id**: Integer, auto-incremented, unique identifier for each task
- **title**: String, required, 1-200 characters
- **description**: String, optional, up to 1000 characters
- **completed**: Boolean, default false, indicates completion status

### Validation Rules
- Title must be 1-200 characters (non-empty)
- Description must be 0-1000 characters (if provided)
- ID must be unique during runtime session
- Completed status must be boolean (true/false)

### State Transitions
- New task: completed = false (default)
- Toggle operation: completed = !completed (switches between true and false)

## In-Memory Storage Model

### Structure
- **tasks**: List of Task objects, maintains order of creation
- **task_lookup**: Dictionary mapping ID to Task object for O(1) lookups
- **next_id**: Integer, tracks the next available ID for auto-increment

### Operations
- Add task: Append to tasks list, add to lookup dictionary, increment next_id
- Get task: Lookup by ID in dictionary
- Update task: Modify fields in existing Task object
- Delete task: Remove from both list and dictionary
- List all tasks: Return entire tasks list
- Toggle completion: Update completed field in existing Task object
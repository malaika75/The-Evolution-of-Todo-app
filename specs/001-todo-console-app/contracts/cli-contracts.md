# CLI Contracts: In-Memory Todo Console Application

## Add Task Operation
- **Command**: User selects option 1 or types "add"
- **Input**: Title (required), Description (optional)
- **Validation**: Title must be 1-200 characters
- **Success Response**: Task created with unique ID, confirmation message
- **Error Response**: Clear error message if validation fails

## View Tasks Operation
- **Command**: User selects option 2 or types "view"
- **Input**: None
- **Success Response**: List all tasks with ID, title, and completion status
- **Error Response**: Message if no tasks exist

## Update Task Operation
- **Command**: User selects option 3 or types "update"
- **Input**: Task ID, new title (optional), new description (optional)
- **Validation**: Task ID must exist, title if provided must be 1-200 characters
- **Success Response**: Task updated successfully message
- **Error Response**: Clear error message if task ID doesn't exist or validation fails

## Delete Task Operation
- **Command**: User selects option 4 or types "delete"
- **Input**: Task ID
- **Validation**: Task ID must exist
- **Success Response**: Task deleted successfully message
- **Error Response**: Clear error message if task ID doesn't exist

## Toggle Task Completion Operation
- **Command**: User selects option 5 or types "toggle"
- **Input**: Task ID
- **Validation**: Task ID must exist
- **Success Response**: Task completion status updated message
- **Error Response**: Clear error message if task ID doesn't exist

## Exit Operation
- **Command**: User selects option 6 or types "exit"
- **Input**: None
- **Success Response**: Program terminates gracefully
- **Error Response**: N/A
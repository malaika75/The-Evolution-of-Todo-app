# Todo Console Application

A command-line Todo application built with Python that stores all data in memory.

## Features

- Add new tasks with title and optional description
- View all tasks with ID, title, and completion status
- Update existing tasks (title and/or description)
- Delete tasks
- Mark tasks as complete/incomplete
- In-memory storage (data persists only during runtime)

## Requirements

- Python 3.8 or higher

## Project Structure

```
src/
├── main.py          # Entry point
├── task.py          # Task model
└── todo_manager.py  # Business logic
```

## Usage

1. Navigate to the project root directory
2. Run the application:
   ```bash
   python src/main.py
   ```

3. The application will present a menu with the following options:
   - 1. Add task
   - 2. View tasks
   - 3. Update task
   - 4. Delete task
   - 5. Mark task complete/incomplete
   - 6. Exit

## Task Model

Each task has the following attributes:
- `id`: Integer, auto-incremented unique identifier
- `title`: String, required (1-200 characters)
- `description`: String, optional (up to 1000 characters)
- `completed`: Boolean, default false

## Implementation Details

- All data is stored in memory only (no files, no database)
- The application follows a clean separation of concerns:
  - `task.py`: Defines the Task model with validation
  - `todo_manager.py`: Handles business logic and in-memory storage
  - `main.py`: Provides the CLI interface
# Quickstart Guide: In-Memory Todo Console Application

## Running the Application

1. Navigate to the project root directory
2. Run the application with Python:
   ```bash
   python src/main.py
   ```

## Using the Application

Once the application starts, you'll see a menu with the following options:

```
Todo Console Application
1. Add task
2. View tasks
3. Update task
4. Delete task
5. Mark task complete/incomplete
6. Exit
Choose an option:
```

### Adding a Task
1. Select option 1 or type "1"
2. Enter a title (required, 1-200 characters)
3. Optionally enter a description (up to 1000 characters)
4. The task will be added with a unique ID

### Viewing Tasks
1. Select option 2 or type "2"
2. All tasks will be displayed with ID, title, and completion status

### Updating a Task
1. Select option 3 or type "3"
2. Enter the task ID you want to update
3. Enter the new title (or press Enter to keep current title)
4. Enter the new description (or press Enter to keep current description)

### Deleting a Task
1. Select option 4 or type "4"
2. Enter the task ID you want to delete
3. Confirm the deletion

### Marking Task Complete/Incomplete
1. Select option 5 or type "5"
2. Enter the task ID you want to toggle
3. The completion status will be switched

### Exiting the Application
1. Select option 6 or type "6"
2. The application will terminate

## Requirements
- Python 3.8 or higher
- No external dependencies required
"""
TodoManager for the Todo Console Application.
Manages tasks in-memory with add, update, delete, list, and toggle operations.
"""

from task import Task


class TodoManager:
    """
    Manages tasks in-memory with add, update, delete, list, and toggle operations.
    """

    def __init__(self):
        """
        Initialize the TodoManager with empty storage.
        """
        self.tasks = []  # List to maintain order of tasks
        self.task_lookup = {}  # Dictionary for O(1) ID lookups
        self.next_id = 1  # Track the next available ID for auto-increment

    def add_task(self, title, description=""):
        """
        Add a new task with the given title and optional description.

        Args:
            title (str): Task title (required)
            description (str): Task description (optional)

        Returns:
            Task: The newly created task
        """
        task = Task(self.next_id, title, description, completed=False)
        self.tasks.append(task)
        self.task_lookup[task.id] = task
        self.next_id += 1
        return task

    def get_task_by_id(self, task_id):
        """
        Get a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The task with the given ID, or None if not found
        """
        return self.task_lookup.get(task_id)

    def list_tasks(self):
        """
        List all tasks.

        Returns:
            list: List of all tasks
        """
        return self.tasks

    def update_task(self, task_id, title=None, description=None):
        """
        Update a task's title and/or description.

        Args:
            task_id (int): ID of the task to update
            title (str, optional): New title
            description (str, optional): New description

        Returns:
            Task: The updated task

        Raises:
            ValueError: If task with given ID doesn't exist
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist")

        task.update(title, description)
        return task

    def delete_task(self, task_id):
        """
        Delete a task by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if task was deleted, False if task didn't exist
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        # Remove from both list and lookup dictionary
        self.tasks.remove(task)
        del self.task_lookup[task_id]

        # The task list is now modified, but we don't need to reassign IDs
        # since we're only removing items
        return True

    def toggle_task_completion(self, task_id):
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): ID of the task to toggle

        Returns:
            Task: The task with toggled completion status

        Raises:
            ValueError: If task with given ID doesn't exist
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist")

        task.completed = not task.completed
        return task

    def get_next_id(self):
        """
        Get the next available ID.

        Returns:
            int: The next available ID
        """
        return self.next_id
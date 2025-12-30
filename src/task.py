"""
Task model for the Todo Console Application.
Represents a single todo item with id, title, description, and completion status.
"""

class Task:
    """
    Represents a todo item with id, title, description, and completion status.
    """

    def __init__(self, task_id, title, description="", completed=False):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Task title (required, 1-200 characters)
            description (str): Task description (optional, up to 1000 characters)
            completed (bool): Completion status (default False)
        """
        self.id = task_id
        self.title = self._validate_title(title)
        self.description = self._validate_description(description)
        self.completed = completed

    def _validate_title(self, title):
        """
        Validate the title according to specification (1-200 characters).

        Args:
            title (str): The title to validate

        Returns:
            str: The validated title

        Raises:
            ValueError: If title doesn't meet requirements
        """
        if not isinstance(title, str):
            raise ValueError("Title must be a string")
        if len(title) < 1 or len(title) > 200:
            raise ValueError("Title must be between 1 and 200 characters")
        return title

    def _validate_description(self, description):
        """
        Validate the description according to specification (0-1000 characters).

        Args:
            description (str): The description to validate

        Returns:
            str: The validated description

        Raises:
            ValueError: If description doesn't meet requirements
        """
        if not isinstance(description, str):
            raise ValueError("Description must be a string")
        if len(description) > 1000:
            raise ValueError("Description must be 1000 characters or less")
        return description

    def __str__(self):
        """
        String representation of the task.

        Returns:
            str: Formatted string representation of the task
        """
        status = "Completed" if self.completed else "Pending"
        return f"[{self.id}] {self.title} - {status}"

    def to_dict(self):
        """
        Convert the task to a dictionary representation.

        Returns:
            dict: Dictionary representation of the task
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }

    def update(self, title=None, description=None):
        """
        Update task title and/or description.

        Args:
            title (str, optional): New title
            description (str, optional): New description
        """
        if title is not None:
            self.title = self._validate_title(title)
        if description is not None:
            self.description = self._validate_description(description)
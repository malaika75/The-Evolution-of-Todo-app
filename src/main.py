#!/usr/bin/env python3
"""
Main entry point for the Todo Console Application.
Provides a CLI menu interface for managing tasks.
"""

from todo_manager import TodoManager
from task import Task


class TodoApp:
    """
    Main application class for the Todo Console Application.
    Provides CLI menu interface for managing tasks.
    """

    def __init__(self):
        """
        Initialize the TodoApp with a TodoManager instance.
        """
        self.todo_manager = TodoManager()
        self.running = True

    def display_menu(self):
        """
        Display the main menu options.
        """
        print("\n" + "="*40)
        print("Todo Console Application")
        print("="*40)
        print("1. Add task")
        print("2. View tasks")
        print("3. Update task")
        print("4. Delete task")
        print("5. Mark task complete/incomplete")
        print("6. Exit")
        print("-"*40)

    def get_user_choice(self):
        """
        Get and validate user's menu choice.

        Returns:
            str: User's choice as a string
        """
        try:
            choice = input("Choose an option: ").strip()
            return choice
        except EOFError:
            # Handle case where input is unavailable (e.g., running in certain environments)
            print("\nExiting due to input unavailability.")
            return "6"  # Return exit option

    def handle_add_task(self):
        """
        Handle adding a new task.
        """
        print("\n--- Add New Task ---")
        try:
            title = input("Enter task title (required): ").strip()
            if not title:
                print("Error: Title is required.")
                return

            description = input("Enter task description (optional, press Enter to skip): ").strip()

            task = self.todo_manager.add_task(title, description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def handle_view_tasks(self):
        """
        Handle viewing all tasks.
        """
        print("\n--- View All Tasks ---")
        tasks = self.todo_manager.list_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print(f"Total tasks: {len(tasks)}")
        for task in tasks:
            status = "✓ Completed" if task.completed else "○ Pending"
            print(f"{task.id}. [{status}] {task.title}")
            if task.description:
                print(f"    Description: {task.description}")

    def handle_update_task(self):
        """
        Handle updating an existing task.
        """
        print("\n--- Update Task ---")
        try:
            task_id_input = input("Enter task ID to update: ").strip()
            if not task_id_input:
                print("Error: Task ID is required.")
                return

            task_id = int(task_id_input)
            task = self.todo_manager.get_task_by_id(task_id)

            if not task:
                print(f"Error: Task with ID {task_id} does not exist.")
                return

            print(f"Current task: {task.title}")
            if task.description:
                print(f"Current description: {task.description}")

            new_title = input(f"Enter new title (or press Enter to keep '{task.title}'): ").strip()
            new_title = new_title if new_title else None

            new_description = input(f"Enter new description (or press Enter to keep current): ").strip()
            new_description = new_description if new_description else None

            updated_task = self.todo_manager.update_task(task_id, new_title, new_description)
            print(f"Task updated successfully.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def handle_delete_task(self):
        """
        Handle deleting a task.
        """
        print("\n--- Delete Task ---")
        try:
            task_id_input = input("Enter task ID to delete: ").strip()
            if not task_id_input:
                print("Error: Task ID is required.")
                return

            task_id = int(task_id_input)
            task = self.todo_manager.get_task_by_id(task_id)

            if not task:
                print(f"Error: Task with ID {task_id} does not exist.")
                return

            print(f"Task to delete: {task.title}")
            confirm = input("Are you sure you want to delete this task? (y/N): ").strip().lower()

            if confirm in ['y', 'yes']:
                success = self.todo_manager.delete_task(task_id)
                if success:
                    print("Task deleted successfully.")
                else:
                    print("Task deletion failed.")
            else:
                print("Task deletion cancelled.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def handle_toggle_task(self):
        """
        Handle toggling a task's completion status.
        """
        print("\n--- Toggle Task Completion ---")
        try:
            task_id_input = input("Enter task ID to toggle: ").strip()
            if not task_id_input:
                print("Error: Task ID is required.")
                return

            task_id = int(task_id_input)
            task = self.todo_manager.get_task_by_id(task_id)

            if not task:
                print(f"Error: Task with ID {task_id} does not exist.")
                return

            self.todo_manager.toggle_task_completion(task_id)
            status = "completed" if task.completed else "pending"
            print(f"Task status updated. Task is now {status}.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def handle_exit(self):
        """
        Handle exiting the application.
        """
        print("Thank you for using the Todo Console Application. Goodbye!")
        self.running = False

    def run(self):
        """
        Run the main application loop.
        """
        print("Welcome to the Todo Console Application!")
        while self.running:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.handle_add_task()
            elif choice == "2":
                self.handle_view_tasks()
            elif choice == "3":
                self.handle_update_task()
            elif choice == "4":
                self.handle_delete_task()
            elif choice == "5":
                self.handle_toggle_task()
            elif choice == "6":
                self.handle_exit()
            else:
                print("Invalid option. Please choose a number from 1 to 6.")


def main():
    """
    Main function to run the application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()
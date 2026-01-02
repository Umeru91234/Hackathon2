"""
Command-line interface for the todo application.
"""
from typing import Optional
from src.services.todo_service import TodoService


class TodoCLI:
    """
    Command-line interface that handles user input and output.
    """

    def __init__(self, todo_service: TodoService):
        self.todo_service = todo_service

    def display_menu(self):
        """Display the main menu with available options."""
        print("\n=== Todo Application ===")
        print("1. Add a new task")
        print("2. View all tasks")
        print("3. Update a task")
        print("4. Delete a task")
        print("5. Mark task as complete")
        print("6. Mark task as incomplete")
        print("7. Help")
        print("8. Exit")
        print("========================")

    def get_user_choice(self) -> str:
        """Get the user's menu choice."""
        return input("Enter your choice (1-8): ").strip()

    def add_task(self):
        """Handle adding a new task."""
        try:
            description = input("Enter task description: ").strip()
            if not description:
                print("Error: Task description cannot be empty")
                return

            task = self.todo_service.add_task(description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error adding task: {e}")

    def view_tasks(self):
        """Handle viewing all tasks."""
        tasks = self.todo_service.get_all_tasks()
        if not tasks:
            print("No tasks found.")
            return

        print("\n--- Tasks ---")
        for task in tasks:
            status = "COMPLETED" if task.completed else "PENDING"
            print(f"[{task.id}] {task.description} - {status}")
        print("-------------")

    def update_task(self):
        """Handle updating a task."""
        try:
            task_id_input = input("Enter task ID to update: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty")
                return

            task_id = int(task_id_input)
            task = self.todo_service.get_task(task_id)
            if task is None:
                print(f"Error: Task with ID {task_id} not found")
                return

            new_description = input(f"Enter new description (current: {task.description}): ").strip()
            if not new_description:
                print("Error: Task description cannot be empty")
                return

            updated_task = self.todo_service.update_task(task_id, new_description)
            if updated_task:
                print(f"Task {task_id} updated successfully")
            else:
                print(f"Error: Failed to update task {task_id}")
        except ValueError as e:
            print(f"Error: Invalid task ID - {e}")
        except Exception as e:
            print(f"Unexpected error updating task: {e}")

    def delete_task(self):
        """Handle deleting a task."""
        try:
            task_id_input = input("Enter task ID to delete: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty")
                return

            task_id = int(task_id_input)
            success = self.todo_service.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted successfully")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except ValueError as e:
            print(f"Error: Invalid task ID - {e}")
        except Exception as e:
            print(f"Unexpected error deleting task: {e}")

    def mark_task_complete(self):
        """Handle marking a task as complete."""
        try:
            task_id_input = input("Enter task ID to mark complete: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty")
                return

            task_id = int(task_id_input)
            task = self.todo_service.mark_task_complete(task_id)
            if task:
                print(f"Task {task_id} marked as complete")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except ValueError as e:
            print(f"Error: Invalid task ID - {e}")
        except Exception as e:
            print(f"Unexpected error marking task complete: {e}")

    def mark_task_incomplete(self):
        """Handle marking a task as incomplete."""
        try:
            task_id_input = input("Enter task ID to mark incomplete: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty")
                return

            task_id = int(task_id_input)
            task = self.todo_service.mark_task_incomplete(task_id)
            if task:
                print(f"Task {task_id} marked as incomplete")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except ValueError as e:
            print(f"Error: Invalid task ID - {e}")
        except Exception as e:
            print(f"Unexpected error marking task incomplete: {e}")

    def show_help(self):
        """Display help information."""
        print("\n--- Help ---")
        print("1. Add a new task: Enter description for a new task")
        print("2. View all tasks: Display all tasks with their status")
        print("3. Update a task: Change the description of an existing task")
        print("4. Delete a task: Remove a task by its ID")
        print("5. Mark task as complete: Mark a task as completed")
        print("6. Mark task as incomplete: Mark a completed task as pending")
        print("7. Help: Show this help message")
        print("8. Exit: Quit the application")
        print("------------")

    def run(self):
        """Main application loop."""
        print("Welcome to the Todo Application!")
        while True:
            try:
                self.display_menu()
                choice = self.get_user_choice()

                if choice == '1':
                    self.add_task()
                elif choice == '2':
                    self.view_tasks()
                elif choice == '3':
                    self.update_task()
                elif choice == '4':
                    self.delete_task()
                elif choice == '5':
                    self.mark_task_complete()
                elif choice == '6':
                    self.mark_task_incomplete()
                elif choice == '7':
                    self.show_help()
                elif choice == '8':
                    print("Thank you for using the Todo Application!")
                    break
                else:
                    print("Invalid choice. Please enter a number between 1-8.")
            except KeyboardInterrupt:
                print("\n\nApplication interrupted. Thank you for using the Todo Application!")
                break
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
                print("Please try again or contact support if the problem persists.")
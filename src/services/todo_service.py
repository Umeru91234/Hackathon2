"""
Todo service that manages the todo lifecycle and implements core operations.
"""
from typing import List, Optional
from src.models.task import Task
from src.lib.store import InMemoryStore


class TodoService:
    """
    Manages todo lifecycle and implements core operations:
    - Add
    - Delete
    - Update
    - View
    - Mark complete
    """

    def __init__(self, store: InMemoryStore):
        self.store = store

    def add_task(self, description: str) -> Task:
        """Add a new task with the given description."""
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")

        task = Task(id=0, description=description.strip(), completed=False)
        return self.store.create_task(task)

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a specific task by ID."""
        return self.store.get_task(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks."""
        return self.store.get_all_tasks()

    def update_task(self, task_id: int, description: str) -> Optional[Task]:
        """Update the description of an existing task."""
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")

        task = self.store.get_task(task_id)
        if task is None:
            return None

        updated_task = Task(id=task_id, description=description.strip(), completed=task.completed)
        return self.store.update_task(task_id, updated_task)

    def validate_task_description(self, description: str) -> bool:
        """Validate that a task description is not empty."""
        if not description or not description.strip():
            return False
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID."""
        return self.store.delete_task(task_id)

    def mark_task_complete(self, task_id: int) -> Optional[Task]:
        """Mark a task as completed."""
        task = self.store.get_task(task_id)
        if task is None:
            return None

        completed_task = Task(id=task_id, description=task.description, completed=True)
        return self.store.update_task(task_id, completed_task)

    def mark_task_incomplete(self, task_id: int) -> Optional[Task]:
        """Mark a task as incomplete."""
        task = self.store.get_task(task_id)
        if task is None:
            return None

        incomplete_task = Task(id=task_id, description=task.description, completed=False)
        return self.store.update_task(task_id, incomplete_task)
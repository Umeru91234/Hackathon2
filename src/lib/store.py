"""
In-memory store for managing tasks during the application session.
"""
from typing import Dict, List, Optional
from src.models.task import Task


class InMemoryStore:
    """
    In-memory store that uses Python data structures to store tasks during the session.
    """

    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def create_task(self, task: Task) -> Task:
        """Add a new task to the store with a unique ID."""
        task.id = self._next_id
        self._next_id += 1
        self._tasks[task.id] = task
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by its ID."""
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Retrieve all tasks in the store."""
        return list(self._tasks.values())

    def update_task(self, task_id: int, updated_task: Task) -> Optional[Task]:
        """Update an existing task in the store."""
        if task_id not in self._tasks:
            return None

        # Preserve the original ID
        updated_task.id = task_id
        self._tasks[task_id] = updated_task
        return updated_task

    def delete_task(self, task_id: int) -> bool:
        """Remove a task from the store by its ID."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
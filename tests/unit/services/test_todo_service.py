"""
Unit tests for the TodoService.
"""
import pytest
from src.models.task import Task
from src.lib.store import InMemoryStore
from src.services.todo_service import TodoService


def test_add_task():
    """Test adding a task to the service."""
    store = InMemoryStore()
    service = TodoService(store)

    task = service.add_task("Test task description")

    assert task.id == 1
    assert task.description == "Test task description"
    assert task.completed is False


def test_add_task_empty_description():
    """Test that adding a task with empty description raises an error."""
    store = InMemoryStore()
    service = TodoService(store)

    with pytest.raises(ValueError, match="Task description cannot be empty"):
        service.add_task("")


def test_add_task_whitespace_description():
    """Test that adding a task with whitespace-only description raises an error."""
    store = InMemoryStore()
    service = TodoService(store)

    with pytest.raises(ValueError, match="Task description cannot be empty"):
        service.add_task("   ")


def test_get_all_tasks_empty():
    """Test getting all tasks when none exist."""
    store = InMemoryStore()
    service = TodoService(store)

    tasks = service.get_all_tasks()

    assert len(tasks) == 0


def test_get_all_tasks_with_tasks():
    """Test getting all tasks when some exist."""
    store = InMemoryStore()
    service = TodoService(store)

    # Add some tasks
    task1 = service.add_task("First task")
    task2 = service.add_task("Second task")

    tasks = service.get_all_tasks()

    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[0].description == "First task"
    assert tasks[1].id == 2
    assert tasks[1].description == "Second task"


def test_get_specific_task():
    """Test getting a specific task by ID."""
    store = InMemoryStore()
    service = TodoService(store)

    added_task = service.add_task("Test task")
    retrieved_task = service.get_task(added_task.id)

    assert retrieved_task is not None
    assert retrieved_task.id == added_task.id
    assert retrieved_task.description == "Test task"
    assert retrieved_task.completed == False


def test_get_nonexistent_task():
    """Test getting a task that doesn't exist."""
    store = InMemoryStore()
    service = TodoService(store)

    retrieved_task = service.get_task(999)

    assert retrieved_task is None


def test_update_task():
    """Test updating a task's description."""
    store = InMemoryStore()
    service = TodoService(store)

    # Add a task
    original_task = service.add_task("Original description")
    assert original_task.description == "Original description"

    # Update the task
    updated_task = service.update_task(original_task.id, "Updated description")

    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.description == "Updated description"
    assert updated_task.completed == False  # Should preserve completion status


def test_update_task_empty_description():
    """Test that updating a task with empty description raises an error."""
    store = InMemoryStore()
    service = TodoService(store)

    # Add a task
    task = service.add_task("Original description")

    # Try to update with empty description
    with pytest.raises(ValueError, match="Task description cannot be empty"):
        service.update_task(task.id, "")


def test_update_task_nonexistent():
    """Test updating a task that doesn't exist."""
    store = InMemoryStore()
    service = TodoService(store)

    result = service.update_task(999, "New description")

    assert result is None


def test_delete_task():
    """Test deleting an existing task."""
    store = InMemoryStore()
    service = TodoService(store)

    # Add a task
    task = service.add_task("Task to delete")

    # Verify it exists
    retrieved_task = service.get_task(task.id)
    assert retrieved_task is not None

    # Delete the task
    success = service.delete_task(task.id)

    assert success is True

    # Verify it no longer exists
    retrieved_task = service.get_task(task.id)
    assert retrieved_task is None


def test_delete_nonexistent_task():
    """Test deleting a task that doesn't exist."""
    store = InMemoryStore()
    service = TodoService(store)

    success = service.delete_task(999)

    assert success is False


def test_delete_task_then_add_new():
    """Test that after deleting a task, new tasks get the next available ID."""
    store = InMemoryStore()
    service = TodoService(store)

    # Add a task
    task1 = service.add_task("First task")
    assert task1.id == 1

    # Delete the task
    service.delete_task(task1.id)

    # Add a new task - it should get ID 2 (next in sequence)
    task2 = service.add_task("Second task")
    assert task2.id == 2


def test_mark_task_complete():
    """Test marking a task as complete."""
    store = InMemoryStore()
    service = TodoService(store)

    # Add an incomplete task
    task = service.add_task("Test task")
    assert task.completed is False

    # Mark it as complete
    completed_task = service.mark_task_complete(task.id)

    assert completed_task is not None
    assert completed_task.id == task.id
    assert completed_task.description == "Test task"
    assert completed_task.completed is True


def test_mark_task_complete_nonexistent():
    """Test marking a non-existent task as complete."""
    store = InMemoryStore()
    service = TodoService(store)

    result = service.mark_task_complete(999)

    assert result is None


def test_mark_task_incomplete():
    """Test marking a task as incomplete."""
    store = InMemoryStore()
    service = TodoService(store)

    # Add a task and mark it as complete
    task = service.add_task("Test task")
    completed_task = service.mark_task_complete(task.id)
    assert completed_task.completed is True

    # Mark it as incomplete
    incomplete_task = service.mark_task_incomplete(task.id)

    assert incomplete_task is not None
    assert incomplete_task.id == task.id
    assert incomplete_task.description == "Test task"
    assert incomplete_task.completed is False


def test_mark_task_incomplete_nonexistent():
    """Test marking a non-existent task as incomplete."""
    store = InMemoryStore()
    service = TodoService(store)

    result = service.mark_task_incomplete(999)

    assert result is None
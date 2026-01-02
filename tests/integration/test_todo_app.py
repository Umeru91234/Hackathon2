"""
Integration tests for the todo application workflow.
"""
from src.lib.store import InMemoryStore
from src.services.todo_service import TodoService
from src.models.task import Task


def test_add_and_view_tasks_workflow():
    """Test the complete workflow of adding and viewing tasks."""
    store = InMemoryStore()
    service = TodoService(store)

    # Initially, no tasks exist
    tasks = service.get_all_tasks()
    assert len(tasks) == 0

    # Add a task
    task1 = service.add_task("First task")
    assert task1.id == 1
    assert task1.description == "First task"
    assert task1.completed is False

    # View tasks - should have 1 task
    tasks = service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].id == 1
    assert tasks[0].description == "First task"
    assert tasks[0].completed is False

    # Add another task
    task2 = service.add_task("Second task")
    assert task2.id == 2
    assert task2.description == "Second task"
    assert task2.completed is False

    # View tasks - should have 2 tasks
    tasks = service.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[0].description == "First task"
    assert tasks[1].id == 2
    assert tasks[1].description == "Second task"


def test_add_multiple_tasks():
    """Test adding multiple tasks and verifying they all exist."""
    store = InMemoryStore()
    service = TodoService(store)

    # Add multiple tasks
    descriptions = ["Task 1", "Task 2", "Task 3", "Task 4", "Task 5"]
    added_tasks = []

    for desc in descriptions:
        task = service.add_task(desc)
        added_tasks.append(task)

    # Verify all tasks were added with correct IDs and descriptions
    tasks = service.get_all_tasks()
    assert len(tasks) == 5

    for i, (task, expected_desc) in enumerate(zip(tasks, descriptions)):
        assert task.id == i + 1
        assert task.description == expected_desc
        assert task.completed is False


def test_task_id_generation():
    """Test that tasks get sequential IDs."""
    store = InMemoryStore()
    service = TodoService(store)

    task1 = service.add_task("First task")
    task2 = service.add_task("Second task")
    task3 = service.add_task("Third task")

    assert task1.id == 1
    assert task2.id == 2
    assert task3.id == 3
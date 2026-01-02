"""
Unit tests for the Task model.
"""
import pytest
from src.models.task import Task


def test_task_creation():
    """Test creating a task with valid parameters."""
    task = Task(id=1, description="Test task", completed=False)
    assert task.id == 1
    assert task.description == "Test task"
    assert task.completed is False


def test_task_creation_completed():
    """Test creating a completed task."""
    task = Task(id=1, description="Test completed task", completed=True)
    assert task.id == 1
    assert task.description == "Test completed task"
    assert task.completed is True


def test_task_description_validation():
    """Test that task creation fails with empty description."""
    with pytest.raises(ValueError, match="Task description cannot be empty"):
        Task(id=1, description="", completed=False)

    with pytest.raises(ValueError, match="Task description cannot be empty"):
        Task(id=1, description="   ", completed=False)  # whitespace only


def test_task_default_completed():
    """Test that task defaults to not completed."""
    task = Task(id=1, description="Test task")
    assert task.completed is False
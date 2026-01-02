"""
Task model representing a single todo item.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with id, description, and completion status.
    """
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.description or not self.description.strip():
            raise ValueError("Task description cannot be empty")
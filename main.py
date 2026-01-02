"""
Main entry point for the Todo Console Application.
"""
from src.lib.store import InMemoryStore
from src.services.todo_service import TodoService
from src.cli.todo_cli import TodoCLI


def main():
    """Initialize and run the todo application."""
    # Initialize the application components
    store = InMemoryStore()
    todo_service = TodoService(store)
    cli = TodoCLI(todo_service)

    # Run the application
    cli.run()


if __name__ == "__main__":
    main()
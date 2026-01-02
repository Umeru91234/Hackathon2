# Quickstart: Todo In-Memory Python Console Application

## Prerequisites
- Python 3.13+ installed
- UV package manager (for dependency management)

## Setup
1. Clone or navigate to the project directory
2. Install dependencies: `uv sync` (if using pyproject.toml) or ensure Python 3.13+ is available
3. Run the application: `python main.py`

## Usage
1. Launch the application with `python main.py`
2. The application will display a menu with available options:
   - Add a new task
   - View all tasks
   - Update a task
   - Delete a task
   - Mark task as complete
   - Exit the application
3. Follow the on-screen prompts for each operation
4. The application runs entirely in memory - all data is lost when the application exits

## Commands
- `add`: Add a new todo task with a description
- `view`: Display all tasks with their status
- `update <id> <new_description>`: Update the description of a task
- `delete <id>`: Remove a task by its ID
- `complete <id>`: Mark a task as completed
- `help`: Display available commands and usage

## Example Workflow
1. Start the application
2. Add a task: "Buy groceries"
3. View all tasks to see the new task
4. Mark the task as complete
5. View tasks again to see the completion status
6. Add more tasks and experiment with different operations
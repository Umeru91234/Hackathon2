# Todo Console Application

A simple in-memory todo console application built with Python.

## Features

- Add, view, update, and delete tasks
- Mark tasks as complete/incomplete
- In-memory storage (data is lost when application exits)
- Command-line interface

## Requirements

- Python 3.13 or higher

## Installation

1. Clone or download the repository
2. Navigate to the project directory
3. Install dependencies (if any) with your preferred method

## Usage

Run the application with:

```bash
python main.py
```

The application will present you with a menu of options:
1. Add a new task
2. View all tasks
3. Update a task
4. Delete a task
5. Mark task as complete
6. Mark task as incomplete
7. Help
8. Exit

## Project Structure

```
src/
├── models/
│   └── task.py          # Task domain model
├── services/
│   └── todo_service.py  # Todo application logic
├── cli/
│   └── todo_cli.py      # Command-line interface
└── lib/
    └── store.py         # In-memory storage implementation

tests/
├── unit/
│   ├── models/
│   ├── services/
│   └── cli/
└── integration/
    └── test_todo_app.py
```

## Architecture

The application follows a layered architecture:
- **CLI Layer**: Handles user input/output
- **Service Layer**: Contains business logic
- **Model Layer**: Defines data structures
- **Storage Layer**: Manages in-memory data storage

## Testing

To run the tests, install pytest and run:

```bash
pytest
```

## License

MIT
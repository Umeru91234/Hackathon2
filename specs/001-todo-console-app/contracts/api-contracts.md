# API Contracts: Todo In-Memory Python Console Application

## Task Management Operations

### Add Task
- **Command**: `add`
- **Input**: Task description string
- **Output**: Success message with assigned task ID
- **Error Cases**:
  - Empty description → Error message
- **Validation**: Description must not be empty

### View Tasks
- **Command**: `view` or `list`
- **Input**: None
- **Output**: List of all tasks with ID, description, and completion status
- **Error Cases**: None (returns empty list if no tasks)

### Update Task
- **Command**: `update <task_id> <new_description>`
- **Input**: Task ID (integer), new description string
- **Output**: Success message
- **Error Cases**:
  - Invalid task ID → Error message
  - Empty description → Error message
- **Validation**: Task must exist, description must not be empty

### Delete Task
- **Command**: `delete <task_id>`
- **Input**: Task ID (integer)
- **Output**: Success message
- **Error Cases**:
  - Invalid task ID → Error message
- **Validation**: Task must exist

### Mark Complete
- **Command**: `complete <task_id>`
- **Input**: Task ID (integer)
- **Output**: Success message
- **Error Cases**:
  - Invalid task ID → Error message
- **Validation**: Task must exist

### Help
- **Command**: `help` or `--help`
- **Input**: None
- **Output**: List of available commands with usage
- **Error Cases**: None

## Data Format

### Task Representation
```
{
  "id": integer,
  "description": string,
  "completed": boolean
}
```

### Success Response
```
{
  "status": "success",
  "message": string,
  "data": optional object
}
```

### Error Response
```
{
  "status": "error",
  "message": string
}
```

## CLI Interface Contract

### Input Format
- Commands are entered as text strings
- Arguments are space-separated
- Task IDs are positive integers

### Output Format
- Human-readable messages for user interaction
- Structured data for potential API extensions
- Clear error messages when operations fail
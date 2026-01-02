# Data Model: Todo In-Memory Python Console Application

## Task Entity

### Fields
- **id**: Integer - Unique identifier for the task (auto-generated)
- **description**: String - The task description text (required, non-empty)
- **completed**: Boolean - Task completion status (default: False)

### Validation Rules
- Description must be provided and not empty
- ID must be unique within the in-memory store
- Task state can be updated (description, completion status)

### State Transitions
- New Task: `pending` (default state when created)
- Update Task: `pending` → `pending` (description update)
- Complete Task: `pending` → `completed`
- Uncomplete Task: `completed` → `pending` (optional feature)

## In-Memory Store Structure

### Data Structure
- **tasks**: Dictionary mapping task IDs to Task objects
- **next_id**: Integer counter for generating unique IDs

### Operations
- **Create**: Add new task to the store with auto-generated unique ID
- **Read**: Retrieve task by ID or list all tasks
- **Update**: Modify task description or completion status
- **Delete**: Remove task from the store by ID

### Constraints
- All data exists only in memory during application session
- No persistence between application runs
- Thread-safe access (for future extension, though not required for Phase I)
# Data Model: Todo Console App

## Entity: Task

### Fields
- **id** (int): Unique sequential identifier, auto-generated starting from 1
- **title** (str): Task title, 1-200 characters, required
- **description** (str): Task description, 0-1000 characters, optional
- **completed** (bool): Completion status, true/false, default false
- **created_at** (str): ISO 8601 timestamp when task was created

### Validation Rules
- **id**: Must be unique, sequential, positive integer
- **title**: 1-200 characters, cannot be empty or whitespace-only
- **description**: 0-1000 characters, can be empty
- **completed**: Boolean value only (true/false)
- **created_at**: ISO 8601 formatted timestamp

### Example
```python
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": False,
    "created_at": "2025-12-29T10:30:00Z"
}
```

## Storage Structure

### In-Memory Storage
- **tasks**: List of task dictionaries
- **next_id**: Integer counter for next task ID

```python
tasks: list[dict] = []
next_id: int = 1
```

## State Transitions

### Task Status
- **Initial State**: completed = False (when added)
- **Transition 1**: pending → completed (when marked complete)
- **Transition 2**: completed → pending (when marked incomplete again)

## Relationships
- No relationships needed - standalone entity
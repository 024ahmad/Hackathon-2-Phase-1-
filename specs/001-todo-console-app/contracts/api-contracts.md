# API Contracts: Todo Console App

## Overview
This document defines the functional contracts for the Todo Console App operations. Since this is a console application, the "API" consists of function interfaces and their expected behaviors.

## Core Operations

### 1. Add Task
**Function**: `add_task(title: str, description: str) -> dict`
**Input**:
- title (str): 1-200 characters, required
- description (str): 0-1000 characters, optional

**Output**:
```python
{
    "id": int,           # New task ID
    "title": str,        # Task title
    "description": str,  # Task description
    "completed": bool,   # False by default
    "created_at": str    # ISO timestamp
}
```

**Contract**:
- Validates title length (1-200 chars)
- Validates title is not empty/whitespace
- Validates description length (0-1000 chars)
- Assigns unique sequential ID
- Sets completion status to False by default
- Returns complete task object

### 2. View All Tasks
**Function**: `get_all_tasks() -> list[dict]`
**Input**: None
**Output**: List of all task objects in storage

**Contract**:
- Returns empty list if no tasks exist
- Returns tasks in order of creation (oldest first)
- Returns complete task objects with all fields

### 3. Get Task by ID
**Function**: `get_task_by_id(task_id: int) -> dict | None`
**Input**: task_id (int): Valid task identifier
**Output**: Task object or None if not found

**Contract**:
- Returns None if task doesn't exist
- Returns complete task object if found
- Validates task_id is positive integer

### 4. Update Task
**Function**: `update_task(task_id: int, title: str | None, description: str | None) -> dict`
**Input**:
- task_id (int): Valid task identifier
- title (str | None): New title or None to keep current
- description (str | None): New description or None to keep current

**Output**: Updated task object

**Contract**:
- Validates task exists before update
- Only updates provided fields (None values don't change existing values)
- Validates new values per creation rules
- Returns updated task object

### 5. Toggle Completion
**Function**: `toggle_complete(task_id: int) -> dict`
**Input**: task_id (int): Valid task identifier
**Output**: Updated task object

**Contract**:
- Validates task exists before toggle
- Switches completed status (True ↔ False)
- Returns updated task object

### 6. Delete Task
**Function**: `delete_task(task_id: int) -> bool`
**Input**: task_id (int): Valid task identifier
**Output**: True if deleted, False if not found

**Contract**:
- Validates task exists before deletion
- Returns False if task doesn't exist
- Returns True after successful deletion
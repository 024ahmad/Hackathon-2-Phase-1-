---
id: 1
title: todo-console-app-spec
stage: spec
date_iso: 2025-12-29
surface: agent
model: claude-sonnet-4-5-20250929
feature: todo-console-app
branch: 001-todo-console-app
user: user
command: /sp.specify
labels:
  - specification
  - todo-app
  - console
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - specs/001-todo-console-app/spec.md
  - specs/001-todo-console-app/checklists/requirements.md
tests_yaml: []
---

# Feature Specification Created: Todo Console App

## Prompt Text

```
# Phase I: Todo Console App - Specification

## Overview
A command-line todo application that stores tasks in-memory, implementing all Basic Level features through spec-driven development using Claude Code.

## Feature Requirements

### 1. Add Task
**User Story**: As a user, I want to add new tasks with title and description.

**Acceptance Criteria**:
- Prompt user for task title (required, 1-200 characters)
- Prompt user for task description (optional, max 1000 characters)
- Auto-assign unique sequential ID starting from 1
- Store task with status "pending" by default
- Display success confirmation with task ID
- Handle empty/whitespace-only titles with error message

**Validation Rules**:
- Title cannot be empty or whitespace only
- Title length: 1-200 characters
- Description length: 0-1000 characters
- Trim leading/trailing whitespace from inputs

### 2. View Task List
**User Story**: As a user, I want to see all my tasks with their status.

**Acceptance Criteria**:
- Display all tasks in a formatted table
- Show: ID, Title, Status, Description (truncated if long)
- Empty list shows friendly message: "No tasks found."
- Status indicators: ✓ (complete) or ○ (pending)
- Number tasks for easy reference

**Display Format**:
```
ID | Status | Title              | Description
---+--------+--------------------+------------------
1  |   ○    | Buy groceries      | Milk, eggs, bread
2  |   ✓    | Call mom           | Weekly check-in
```

### 3. Update Task
**User Story**: As a user, I want to modify existing task details.

**Acceptance Criteria**:
- Prompt user for task ID
- Validate task exists
- Allow updating title and/or description
- Show current values before update
- Option to keep existing value (press Enter to skip)
- Display success confirmation with updated details
- Handle invalid ID with error message

### 4. Mark as Complete
**User Story**: As a user, I want to toggle task completion status.

**Acceptance Criteria**:
- Prompt user for task ID
- Validate task exists
- Toggle between "pending" and "completed"
- Display new status after toggle
- Handle invalid ID with error message

### 5. Delete Task
**User Story**: As a user, I want to remove tasks from the list.

**Acceptance Criteria**:
- Prompt user for task ID
- Validate task exists
- Show task details before deletion
- Confirm deletion (y/n)
- Remove task from storage
- Display success confirmation
- Handle invalid ID with error message
- Handle cancellation gracefully

## Data Model

### Task Object
```python
task = {
    "id": int,           # Unique sequential ID
    "title": str,        # 1-200 characters
    "description": str,  # 0-1000 characters
    "completed": bool,   # True/False
    "created_at": str    # ISO timestamp
}
```

### Storage
- In-memory list: `tasks = []`
- No persistence between runs
- Sequential ID counter maintained

## User Interface

### Main Menu
```
=== TODO CONSOLE APP ===

1. Add Task
2. View Tasks
3. Update Task
4. Mark Complete/Incomplete
5. Delete Task
6. Exit

Choose an option (1-6):
```

### Error Messages
- **Invalid menu choice**: "Invalid option. Please choose 1-6."
- **Invalid task ID**: "Task not found. Please enter a valid ID."
- **Empty title**: "Title cannot be empty. Please enter a valid title."
- **Title too long**: "Title must be 200 characters or less."
- **Description too long**: "Description must be 1000 characters or less."

### Success Messages
- **Task added**: "✓ Task #[ID] added successfully."
- **Task updated**: "✓ Task #[ID] updated successfully."
- **Task completed**: "✓ Task #[ID] marked as [completed/pending]."
- **Task deleted**: "✓ Task #[ID] deleted successfully."

## Technical Implementation

### Technology Stack
- **Python**: 3.13+
- **Package Manager**: UV (for faster dependency resolution)
- **Dependencies**: None (standard library only for Phase 1)
- **Environment**: Virtual environment via `uv venv`

### Project Structure
```
todo-console/
├── src/
│   ├── __init__.py
│   ├── main.py          # Entry point, main menu loop
│   ├── task_manager.py  # Core task operations
│   └── ui.py            # Display and input utilities
├── specs/
│   └── spec.md
├── .gitignore
├── .python-version      # Python version for UV
├── pyproject.toml       # UV project configuration
├── CLAUDE.md
├── README.md
└── constitution.md
```

### UV Setup Commands
```bash
# Install UV (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create project with UV
uv init todo-console-app
cd todo-console-app

# Set Python version
uv python pin 3.13

# Create virtual environment
uv venv

# Activate virtual environment

# Run the application
uv run src/main.py
```

### Module Responsibilities

**main.py**: Main menu loop, user input routing, application entry point

**task_manager.py**: Task CRUD operations (add, view, update, delete, toggle), in-memory storage management, ID generation

**ui.py**: Display formatting, input validation, error message display, success confirmations

### Input Validation
All user inputs must be validated before processing. Numeric inputs checked for valid integers. String inputs stripped of whitespace. Length constraints enforced. Task ID existence verified.

### Error Handling
Use try-except blocks for all user input. Validate before operations, not during. Provide helpful error messages. Never crash - always return to menu.

## Development Workflow

1. Read this specification thoroughly
2. Generate code using Claude Code with temperature 0.1-0.3
3. Test each feature individually
4. Test error cases and edge cases
5. Verify all acceptance criteria met
6. Document any deviations in implementation notes

## Testing Checklist

- [ ] Add task with valid inputs
- [ ] Add task with empty title (should fail)
- [ ] Add task with too-long title (should fail)
- [ ] View empty task list
- [ ] View populated task list
- [ ] Update existing task
- [ ] Update non-existent task (should fail)
- [ ] Mark task complete
- [ ] Mark task incomplete (toggle)
- [ ] Mark non-existent task (should fail)
- [ ] Delete existing task with confirmation
- [ ] Delete task with cancellation
- [ ] Delete non-existent task (should fail)
- [ ] Invalid menu choices handled gracefully
- [ ] Exit command works properly

## Constraints

- **Package Manager**: Must use UV for project management
- **Dependencies**: No external libraries (standard library only)
- **Storage**: In-memory storage only (no files/databases)
- **Python Version**: 3.13+ required
- **Environment**: Must use virtual environment via `uv venv`
- **Type Hints**: Required for all functions
- **Docstrings**: Required for all modules and functions

## Deliverables

1. **GitHub Repository** with:
   - Constitution file
   - This specification in `/specs/spec.md`
   - Source code in `/src`
   - `README.md` with setup instructions
   - `CLAUDE.md` with Claude Code instructions
   - `.gitignore` (must include `.venv/`)
   - `pyproject.toml` (UV configuration)

2. **Working Console Application** demonstrating:
   - Adding tasks with title and description
   - Listing all tasks with status indicators
   - Updating task details
   - Deleting tasks by ID
   - Marking tasks as complete/incomplete

---

**Version**: 1.0
**Phase**: I - Console App
**Due Date**: December 7, 2025
**Points**: 100
**Last Updated**: 2025-12-29
```

## Response Text

Feature specification for Todo Console App has been successfully created with:
- 5 prioritized user stories (P1-P4) covering all core functionality
- Detailed acceptance scenarios for each user story
- 12 functional requirements (FR-001 to FR-012)
- Key entity definition for Task
- 5 measurable success criteria (SC-001 to SC-005)
- Edge cases identified for error handling
- Quality checklist created and validated

Specification is ready for the next phase of development planning.
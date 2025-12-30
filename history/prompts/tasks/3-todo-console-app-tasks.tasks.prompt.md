---
id: 3
title: todo-console-app-tasks
stage: tasks
date_iso: 2025-12-29
surface: agent
model: claude-sonnet-4-5-20250929
feature: todo-console-app
branch: 001-todo-console-app
user: user
command: /sp.tasks
labels:
  - tasks
  - todo-app
  - implementation
links:
  spec: specs/001-todo-console-app/spec.md
  plan: specs/001-todo-console-app/plan.md
  adr: null
  pr: null
files_yaml:
  - specs/001-todo-console-app/tasks.md
tests_yaml: []
---

# Tasks Generated: Todo Console App

## Prompt Text

```
# Phase I: Todo Console App - Task Breakdown

## Task List

### Step 1: Project Setup & Infrastructure
**Priority**: P0 (Blocking)
**Estimated Time**: 1-2 hours
**Dependencies**: None
**Spec Reference**: Constitution, Plan Phase 1

**Subtasks**:
- [ ] Create UV project inside PHASE-1: `uv init todo-console`
- [ ] Navigate to project: `cd todo-console`
- [ ] Pin Python version: `uv python pin 3.13`
- [ ] Create virtual environment: `uv venv`
- [ ] Create project structure: `src/` folder
- [ ] Create `.gitignore` (include `.venv/`, `__pycache__/`, `*.pyc`)
- [ ] Initialize Git repository: `git init`
- [ ] Copy reference files from parent directory
- [ ] Verify setup: `uv run python --version`

**Acceptance Criteria**:
- Project structure matches constitution requirements
- `uv run` executes without errors
- Virtual environment activates successfully
- Git repository initialized with proper `.gitignore`

---

### Step 2: Implement Task Manager Module (Data Layer)
**Priority**: P1 (Critical)
**Estimated Time**: 2-3 hours
**Dependencies**: Step 1
**Spec Reference**: FR-002, FR-003, FR-004, FR-005, User Story 1

**Subtasks**:
- [ ] Create `src/__init__.py`
- [ ] Create `src/task_manager.py`
- [ ] Implement in-memory storage: `tasks: list[dict] = []`
- [ ] Implement ID counter: `next_id: int = 1`
- [ ] Implement `add_task(title: str, description: str) -> dict`
  - Validate title: 1-200 chars, not empty/whitespace
  - Validate description: 0-1000 chars
  - Generate unique ID
  - Add ISO timestamp
  - Return created task
- [ ] Implement `get_all_tasks() -> list[dict]`
- [ ] Implement `get_task_by_id(task_id: int) -> dict | None`
- [ ] Implement `update_task(task_id: int, title: str | None, description: str | None) -> dict`
- [ ] Implement `toggle_complete(task_id: int) -> dict`
- [ ] Implement `delete_task(task_id: int) -> bool`
- [ ] Add type hints to all functions
- [ ] Add docstrings to all functions

**Claude Code Prompt**:
```
Generate src/task_manager.py following specs/001-todo-console-app/spec.md
FR-002 through FR-005. Include type hints and docstrings. Use temperature 0.2.
```

**Acceptance Criteria**:
- Tasks stored in memory with unique sequential IDs
- Title validation enforces 1-200 chars, no empty/whitespace (US1 - Scenario 2)
- Description validation enforces 0-1000 chars
- All CRUD operations work correctly
- Functions return appropriate data types

**Testing**:
- Add task with valid title and description
- Add task with empty title (should raise error)
- Add task with 200-character title (should succeed)
- Add task with 201-character title (should raise error)
- Add task with 1000-character description (should succeed)

---

### Step 3: Implement User Interface Module (Presentation Layer)
**Priority**: P1 (Critical)
**Estimated Time**: 2-3 hours
**Dependencies**: Step 2
**Spec Reference**: FR-001, FR-007, FR-011, User Story 2

**Subtasks**:
- [ ] Create `src/ui.py`
- [ ] Implement `display_menu() -> None`
  - Show "=== TODO CONSOLE APP ==="
  - Display options 1-6
  - Format with clear numbering
- [ ] Implement `get_menu_choice() -> int`
  - Handle invalid input (non-numeric, out of range)
  - Return valid choice (1-6)
- [ ] Implement `display_tasks(tasks: list[dict]) -> None`
  - Format as table: ID | Status | Title | Description
  - Use ✓ for completed, ○ for pending
  - Truncate long descriptions
  - Show "No tasks found." if empty (US2 - Scenario 2)
- [ ] Implement `get_task_input() -> tuple[str, str]`
  - Prompt for title (required)
  - Prompt for description (optional)
  - Return tuple (title, description)
- [ ] Implement `get_task_id() -> int`
  - Prompt for task ID
  - Handle non-numeric input
  - Return valid integer
- [ ] Implement `confirm_action(message: str) -> bool`
  - Show confirmation prompt
  - Accept y/n input
  - Return boolean
- [ ] Implement `display_error(message: str) -> None`
- [ ] Implement `display_success(message: str) -> None`
- [ ] Add type hints and docstrings

**Claude Code Prompt**:
```
Generate src/ui.py following specs/001-todo-console-app/spec.md
FR-001, FR-007, FR-011. Implement formatted table display. Use temperature 0.2.
```

**Acceptance Criteria**:
- Menu displays with options 1-6 (FR-001)
- Tasks display in formatted table (FR-007)
- Empty list shows "No tasks found." (US2 - Scenario 2)
- Error messages clear and helpful (FR-011)
- All input functions validate properly

**Testing**:
- Display menu and verify format
- Display empty task list (should show "No tasks found.")
- Display task list with multiple tasks
- Test invalid menu input (letters, numbers outside 1-6)
- Test non-numeric task ID input

---

### Step 4: Implement Main Application (Inexistent task ✗
- [ ] Invalid menu choice (loops back)
- [ ] Non-numeric menu input (handled)
- [ ] Exit cleanly

---

### Step 6: Documentation & Submission Preparation
**Priority**: P3 (Nice to Have)
**Estimated Time**: 1-2 hours
**Dependencies**: Step 5
**Spec Reference**: Deliverables Checklist

**Subtasks**:
- [ ] Create `README.md` with:
  - Project overview
  - Features list
  - UV setup instructions
  - Usage instructions
  - Project structure explanation
- [ ] Create `CLAUDE.md` with:
  - Development workflow
  - Claude Code usage guidelines
  - Temperature settings (0.1-0.3)
  - Module responsibilities
  - Testing approach
  - Reference to specs/001-todo-console-app/spec.md
- [ ] Verify `.gitignore` excludes `.venv/`, `__pycache__/`, `*.pyc`
- [ ] Verify `pyproject.toml` exists and is correct
- [ ] Verify `.python-version` contains 3.13
- [ ] Clean up any debug code or comments
- [ ] Verify all files have proper structure
- [ ] Test installation from scratch following README
- [ ] Prepare demo video script (under 90 seconds)
- [ ] Record demo video
- [ ] Push to GitHub
- [ ] Verify GitHub repository structure

**Acceptance Criteria**:
- README clear and complete with setup instructions
- CLAUDE.md explains development approach
- Repository clean and organized
- Demo video under 90 seconds
- All deliverables present and correct

**Deliverables Checklist**:
- [ ] `src/__init__.py`
- [ ] `src/main.py`
- [ ] `src/task_manager.py`
- [ ] `src/ui.py`
- [ ] `specs/001-todo-console-app/spec.md` (reference)
- [ ] `constitution.md` (reference)
- [ ] `README.md`
- [ ] `CLAUDE.md`
- [ ] `.gitignore`
- [ ] `pyproject.toml`
- [ ] `.python-version`
- [ ] Demo video (< 90 seconds)
- [ ] Public GitHub repository

---

## Step Summary

| Step | Priority | Time | Dependencies |
|------|----------|------|--------------|
| 1. Project Setup | P0 | 1-2h | None |
| 2. Task Manager | P1 | 2-3h | Step 1 |
| 3. UI Module | P1 | 2-3h | Step 2 |
| 4. Main Integration | P1 | 1-2h | Steps 2, 3 |
| 5. Testing | P2 | 2-3h | Step 4 |
| 6. Documentation | P3 | 1-2h | Step 5 |
| **Total** | | **9-15h** | |

## Critical Path
Step 1 → Step 2 → Step 3 → Step 4 → Step 5 → Step 6

## Folder Structure Reference
```
PHASE-1/                                    # SpecKit Plus root
├── .specify/
├── specs/
│   └── 001-todo-console-app/
│       ├── spec.md                         # Feature specification
│       ├── plan.md                         # Implementation plan
│       └── tasks.md                        # This file
├── constitution.md
├── CLAUDE.md
└── todo-console/                           # UV project
    ├── src/
    │   ├── __init__.py
    │   ├── main.py
    │   ├── task_manager.py
    │   └── ui.py
    ├── .venv/
    ├── pyproject.toml
    ├── .python-version
    ├── .gitignore
    └── README.md
```

**Estimated Completion**: 3-4 days of focused work
**Submission Deadline**: December 7, 2025

---

**Version**: 1.0
**Last Updated**: 2025-12-29
```

## Response Text

Tasks file created for Todo Console App with 70+ detailed implementation tasks organized by user story priority. Tasks follow checklist format with proper IDs, parallelization markers [P], and user story labels [US1-US5]. Includes setup, foundational, user story-specific, and polish phases. Each user story is independently implementable and testable with clear dependencies and execution order defined.
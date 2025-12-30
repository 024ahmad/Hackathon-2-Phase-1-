---
id: 2
title: todo-console-app-plan
stage: plan
date_iso: 2025-12-29
surface: agent
model: claude-sonnet-4-5-20250929
feature: todo-console-app
branch: 001-todo-console-app
user: user
command: /sp.plan
labels:
  - planning
  - todo-app
  - architecture
links:
  spec: specs/001-todo-console-app/spec.md
  ticket: null
  adr: null
  pr: null
files_yaml:
  - specs/001-todo-console-app/plan.md
  - specs/001-todo-console-app/research.md
  - specs/001-todo-console-app/data-model.md
  - specs/001-todo-console-app/quickstart.md
  - specs/001-todo-console-app/contracts/api-contracts.md
tests_yaml: []
---

# Implementation Plan Created: Todo Console App

## Prompt Text

```
```markdown
# Phase I: Todo Console App - Implementation Plan

## Project Overview
Build a command-line todo application with in-memory storage following spec-driven development principles using Claude Code and UV package manager.

## Implementation Strategy

### Phase Approach
**Single-phase delivery**: All features implemented together as they are tightly coupled through shared data model and UI framework.

**Rationale**: Console app is small enough to implement in one iteration. Breaking into smaller phases would add unnecessary overhead since all features share the same in-memory storage and UI components.

## Development Phases

### Phase 1: Project Setup & Infrastructure (P0 - Blocking)
**Duration**: 1-2 hours
**Priority**: Foundation layer

**Deliverables**:
- Initialize UV project with `uv init`
- Set Python version to 3.13 with `uv python pin 3.13`
- Create virtual environment with `uv venv`
- Setup project structure (src/, specs/)
- Create `.gitignore` excluding `.venv/`
- Initialize Git repository

**Dependencies**: None

**Success Criteria**:
- `uv run src/main.py` executes without errors
- Virtual environment activates successfully
- All required directories exist

**Testing**: Verify project structure matches constitution requirements

---

### Phase 2: Core Data Layer - Task Manager (P1 - Critical)
**Duration**: 2-3 hours
**Priority**: Enables FR-002, FR-003, FR-004, FR-005

**Deliverables**:
- `src/task_manager.py` with:
  - In-memory task storage (`tasks: list[dict]`)
  - ID generation (`next_id: int`)
  - `add_task(title: str, description: str) -> dict`
  - `get_all_tasks() -> list[dict]`
  - `get_task_by_id(task_id: int) -> dict | None`
  - `update_task(task_id: int, title: str | None, description: str | None) -> dict`
  - `toggle_complete(task_id: int) -> dict`
  - `delete_task(task_id: int) -> bool`
  - Input validation functions

**Dependencies**: Phase 1 complete

**Success Criteria**:
- **SC-004**: Task data persists correctly in memory with proper ID assignment
- FR-002: In-memory storage works without persistence
- FR-003: Unique sequential IDs starting from 1
- FR-004: Title validation (1-200 chars, not empty/whitespace)
- FR-005: Description validation (0-1000 chars)

**Testing**:
- User Story 1 - Acceptance Scenario 2: Empty/whitespace title validation
- Edge Case: Title exactly 200 characters
- Edge Case: Description exactly 1000 characters

---

### Phase 3: User Interface Layer (P1 - Critical)
**Duration**: 2-3 hours
**Priority**: Enables FR-001, FR-007, FR-011

**Deliverables**:
- `src/ui.py` with:
  - `display_menu() -> None` - Show numbered menu (1-6)
  - `get_menu_choice() -> int` - Handle menu input
  - `display_tasks(tasks: list[dict]) -> None` - Formatted table
  - `get_task_input() -> tuple[str, str]` - Title & description prompts
  - `get_task_id() -> int` - Task ID prompt
  - `confirm_action(message: str) -> bool` - Yes/no confirmation
  - `display_error(message: str) -> None` - Error formatting
  - `display_success(message: str) -> None` - Success formatting

**Dependencies**: Phase 2 complete

**Success Criteria**:
- FR-001: Command-line interface with numbered menu (1-6)
- FR-007: Tasks displayed in formatted table
- FR-011: Error messages for invalid inputs

**Testing**:
- User Story 2 - Acceptance Scenario 2: Empty list shows "No tasks found."
- Edge Case: Invalid menu choices handled
- Edge Case: Non-numeric task ID input

---

### Phase 4: Application Integration & Menu Routing (P1 - Critical)
**Duration**: 1-2 hours
**Priority**: Enables FR-006, FR-008, FR-009, FR-010, FR-012

**Deliverables**:
- `src/main.py` with:
  - `main() -> None` - Application entry point and main loop
  - `handle_add_task() -> None` - Route to add functionality
  - `handle_view_tasks() -> None` - Route to view functionality
  - `handle_update_task() -> None` - Route to update functionality
  - `handle_mark_complete() -> None` - Route to toggle functionality
  - `handle_delete_task() -> None` - Route to delete functionality

**Dependencies**: Phase 2 and 3 complete

**Success Criteria**:
- **SC-002**: All five core operations work without crashes
- **SC-005**: Users can navigate menu with 95% success rate
- FR-006: Add tasks with title and optional description
- FR-008: Update existing task details
- FR-009: Toggle task completion status
- FR-010: Delete tasks after confirmation
- FR-012: Return to main menu after operations

**Testing**:
- User Story 1 - Acceptance Scenario 1: Add valid task
- User Story 3 - Acceptance Scenario 1: Update existing task
- User Story 4 - Acceptance Scenario 1 & 2: Toggle completion
- User Story 5 - Acceptance Scenario 1: Delete with confirmation

---

### Phase 5: Comprehensive Testing & Edge Cases (P2 - Important)
**Duration**: 2-3 hours
**Priority**: Quality assurance

**Deliverables**:
- Manual testing against all acceptance scenarios
- Edge case verification
- Bug fixes and refinements

**Dependencies**: Phase 4 complete

**Success Criteria**:
- **SC-001**: Users can add task in under 30 seconds
- **SC-003**: 100% invalid inputs handled gracefully
- All edge cases from spec resolved

**Testing Checklist**:
- [ ] User Story 1 - Both acceptance scenarios
- [ ] User Story 2 - Both acceptance scenarios
- [ ] User Story 3 - Both acceptance scenarios
- [ ] User Story 4 - Both acceptance scenarios
- [ ] User Story 5 - Both acceptance scenarios
- [ ] Edge Case: Title > 200 characters
- [ ] Edge Case: Invalid menu choices
- [ ] Edge Case: Non-numeric task ID
- [ ] Edge Case: Empty task list operations
- [ ] Edge Case: Cancelled deletion

---

### Phase 6: Documentation & Submission Prep (P3 - Nice to Have)
**Duration**: 1-2 hours
**Priority**: Submission requirements

**Deliverables**:
- `README.md` with setup and usage instructions
- `CLAUDE.md` with development guidelines
- Demo video preparation (under 90 seconds)
- GitHub repository cleanup

**Dependencies**: Phase 5 complete

**Success Criteria**:
- Documentation clear and complete
- Repository ready for submission
- Demo video under 90 seconds

## Priority Breakdown

### P1 - Core Essentials (Must Have)
Based on User Story priorities from spec:
- **User Story 1** (P1): Add New Tasks - Most critical functionality
- **User Story 2** (P2): View Task List - Essential for overview
- **User Story 3** (P3): Update Task Details - Important for accuracy
- **User Story 4** (P3): Mark Complete/Incomplete - Track progress
- **User Story 5** (P4): Delete Tasks - Maintenance function

## Technical Architecture

### Module Responsibilities

**`task_manager.py`** (Data Layer)
- Maintain in-memory task storage
- Generate unique sequential IDs
- Implement CRUD operations
- Validate all task data against FR-004 and FR-005

**`ui.py`** (Presentation Layer)
- Display formatted menu (FR-001)
- Handle all user input with validation
- Format task list as table (FR-007)
- Display error messages (FR-011)

**`main.py`** (Application Layer)
- Main event loop
- Menu routing logic
- Integration of task_manager and ui modules
- Ensure return to menu (FR-012)

### Data Model

```python
# Task Structure (Key Entity from spec)
{
    "id": int,              # Unique sequential ID
    "title": str,           # 1-200 characters, required
    "description": str,     # 0-1000 characters, optional
    "completed": bool,      # True or False
    "created_at": str       # ISO 8601 timestamp
}

# Storage
tasks: list[dict] = []
next_id: int = 1
```

## Validation Matrix

| Requirement | Validation Rule | Error Message | Spec Reference |
|-------------|----------------|---------------|----------------|
| FR-004 | Title 1-200 chars | "Title must be 200 characters or less." | User Story 1 |
| FR-004 | Title not empty | "Title cannot be empty. Please enter a valid title." | US1 - Scenario 2 |
| FR-005 | Description 0-1000 chars | "Description must be 1000 characters or less." | Spec constraint |
| Menu Input | Choice 1-6 | "Invalid option. Please choose 1-6." | Edge case |
| Task ID | Must exist | "Task not found. Please enter a valid ID." | US3 - Scenario 2 |

## Testing Strategy

### Acceptance Scenario Coverage

**User Story 1 (Add Tasks)**
- ✅ Scenario 1: Valid title + description → Task created with ID
- ✅ Scenario 2: Empty/whitespace title → Error message

**User Story 2 (View Tasks)**
- ✅ Scenario 1: Multiple tasks → Formatted table display
- ✅ Scenario 2: No tasks → "No tasks found."

**User Story 3 (Update Tasks)**
- ✅ Scenario 1: Valid update → Task details changed
- ✅ Scenario 2: Invalid ID → Error message

**User Story 4 (Mark Complete)**
- ✅ Scenario 1: Toggle pending → completed
- ✅ Scenario 2: Toggle completed → pending

**User Story 5 (Delete Tasks)**
- ✅ Scenario 1: Confirm deletion → Task removed
- ✅ Scenario 2: Invalid ID → Error message

### Edge Case Coverage
All edge cases from spec must be tested:
- Title exceeds 200 characters
- Invalid menu choices
- Non-numeric task ID input
- Empty task list operations
- Cancelled deletion after prompt

## Development Workflow

### Claude Code Integration

**Temperature Setting**: 0.1-0.3 (per constitution - consistency over creativity)

**Prompts for Each Phase**:

```bash
# Phase 2
"Generate src/task_manager.py following specs/001-todo-console-app/spec.md FR-002 through FR-005. Include type hints and docstrings."

# Phase 3
"Generate src/ui.py following specs/001-todo-console-app/spec.md FR-001, FR-007, FR-011. Implement formatted table display."

# Phase 4
"Generate src/main.py integrating task_manager and ui modules per specs/001-todo-console-app/spec.md FR-006 through FR-012."

# Refinement
"Add comprehensive error handling for all edge cases listed in specs/001-todo-console-app/spec.md"
```

## Risk Management

| Risk | Impact | Mitigation | Reference |
|------|--------|------------|-----------|
| UV not installed | High | Include installation in README | Constitution |
| Python < 3.13 | Medium | Pin version in `.python-version` | Tech Stack |
| Edge case bugs | Medium | Phase 5 dedicated testing | SC-003 |
| Invalid input crashes | High | Comprehensive validation in ui.py | FR-011, SC-002 |

## Success Metrics Mapping

### SC-001: Add task in under 30 seconds
- Simple menu navigation (3 key presses: menu choice, title, description)
- Clear prompts with instant feedback

### SC-002: All operations work without crashes
- Try-except blocks around all user input
- Validation before any operation
- Graceful error returns

### SC-003: 100% invalid inputs handled
- Menu choice validation (1-6 only)
- Task ID validation (must exist)
- Title/description length validation
- Type validation (int for IDs)

### SC-004: Data persists in memory
- Global tasks list maintained
- Sequential ID counter never resets
- No data loss during session

### SC-005: 95% navigation success
- Numbered menu (1-6)
- Clear option descriptions
- Invalid choice loops back to menu

## Timeline

| Phase | Duration | Cumulative | Priority |
|-------|----------|------------|----------|
| 1. Setup | 1-2 hours | 2h | P0 |
| 2. Data Layer | 2-3 hours | 5h | P1 |
| 3. UI Layer | 2-3 hours | 8h | P1 |
| 4. Integration | 1-2 hours | 10h | P1 |
| 5. Testing | 2-3 hours | 13h | P2 |
| 6. Documentation | 1-2 hours | 15h | P3 |
| **Total** | **9-15 hours** | | |

**Target Completion**: December 7, 2025 (3-4 days of focused work)

## Deliverables Checklist

### Repository Structure (Per Constitution)
- [ ] `src/__init__.py`
- [ ] `src/main.py`
- [ ] `src/task_manager.py`
- [ ] `src/ui.py`
- [ ] `specs/001-todo-console-app/spec.md` (provided)
- [ ] `constitution.md` (provided)
- [ ] `README.md` with UV setup instructions
- [ ] `CLAUDE.md` with development guidelines
- [ ] `.gitignore` (must exclude `.venv/`)
- [ ] `pyproject.toml` (UV configuration)
- [ ] `.python-version` (3.13)

### Functional Requirements Coverage
- [ ] FR-001: Numbered menu (1-6)
- [ ] FR-002: In-memory storage
- [ ] FR-003: Sequential IDs from 1
- [ ] FR-004: Title validation
- [ ] FR-005: Description validation
- [ ] FR-006: Add task functionality
- [ ] FR-007: Formatted task display
- [ ] FR-008: Update task functionality
- [ ] FR-009: Toggle completion
- [ ] FR-010: Delete with confirmation
- [ ] FR-011: Error messages
- [ ] FR-012: Return to menu

### Success Criteria Verification
- [ ] SC-001: Add task < 30 seconds
- [ ] SC-002: No crashes in any operation
- [ ] SC-003: All invalid inputs handled
- [ ] SC-004: Memory persistence works
- [ ] SC-005: 95% navigation success

---

**Version**: 1.0
**Based On**: Feature Specification 001-todo-console-app
**Due Date**: December 7, 2025
**Points**: 100
**Last Updated**: 2025-12-29
```
```

## Response Text

Implementation plan for Todo Console App has been successfully created with:

1. **Plan Document**: specs/001-todo-console-app/plan.md - Complete implementation plan with technical context, constitution compliance check, and project structure

2. **Research Document**: specs/001-todo-console-app/research.md - Technical decisions with rationale and alternatives considered

3. **Data Model**: specs/001-todo-console-app/data-model.md - Complete Task entity definition with fields, validation rules, and storage structure

4. **Quickstart Guide**: specs/001-todo-console-app/quickstart.md - Setup and usage instructions

5. **API Contracts**: specs/001-todo-console-app/contracts/api-contracts.md - Function interfaces and behavioral contracts

6. **Agent Context Updated**: CLAUDE.md updated with project-specific context

All artifacts created according to spec-driven development principles with full constitution compliance. Ready for the next phase of development.
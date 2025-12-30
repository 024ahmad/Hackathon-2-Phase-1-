---
description: "Task list template for feature implementation"
---

# Tasks: Todo Console App

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/` or `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create UV project: `uv init todo-console-app`
- [x] T002 Navigate to project: `cd todo-console-app`
- [x] T003 Pin Python version: `uv python pin 3.13`
- [x] T004 Create virtual environment: `uv venv`
- [x] T005 Create project structure: `mkdir -p src/`
- [x] T006 Create `.gitignore` with `.venv/`, `__pycache__/`, `*.pyc`
- [x] T007 Initialize Git repository: `git init`
- [x] T008 Verify setup: `uv run python --version`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T009 [P] Create `src/__init__.py`
- [x] T010 [P] Create in-memory storage structure in `src/task_manager.py`
- [x] T011 [P] Create task validation functions in `src/task_manager.py`
- [x] T012 [P] Create basic UI functions in `src/ui.py`
- [x] T013 [P] Create main application structure in `src/main.py`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with title and description so they can keep track of pending work

**Independent Test**: Can be fully tested by adding a new task with a title and description, and verifying it appears in the task list with a unique ID and pending status.

### Implementation for User Story 1

- [x] T014 [P] [US1] Implement `add_task(title: str, description: str) -> dict` in src/task_manager.py
- [x] T015 [P] [US1] Add title validation (1-200 chars, not empty/whitespace) in src/task_manager.py
- [x] T016 [P] [US1] Add description validation (0-1000 chars) in src/task_manager.py
- [x] T017 [US1] Add unique ID generation in src/task_manager.py
- [x] T018 [US1] Add ISO timestamp creation in src/task_manager.py
- [x] T019 [US1] Implement `get_task_input() -> tuple[str, str]` in src/ui.py
- [x] T020 [US1] Create menu option "Add Task" in src/ui.py
- [x] T021 [US1] Implement add task handler in src/main.py
- [x] T022 [US1] Add type hints and docstrings to all functions

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P2)

**Goal**: Enable users to see all tasks with their status so they can understand what they need to do

**Independent Test**: Can be fully tested by viewing the task list after adding tasks and confirming they are displayed with correct status indicators and details.

### Implementation for User Story 2

- [x] T023 [P] [US2] Implement `get_all_tasks() -> list[dict]` in src/task_manager.py
- [x] T024 [P] [US2] Implement `display_tasks(tasks: list[dict]) -> None` in src/ui.py
- [x] T025 [US2] Format table display: ID | Status | Title | Description
- [x] T026 [US2] Add status indicators (✓ for completed, ○ for pending) in src/ui.py
- [x] T027 [US2] Add description truncation for long descriptions in src/ui.py
- [x] T028 [US2] Add "No tasks found." message when list is empty in src/ui.py
- [x] T029 [US2] Create menu option "View Tasks" in src/ui.py
- [x] T030 [US2] Implement view tasks handler in src/main.py
- [x] T031 [US2] Add type hints and docstrings to all functions

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task Details (Priority: P3)

**Goal**: Enable users to modify existing task details so they can correct mistakes or update information

**Independent Test**: Can be fully tested by updating an existing task's title or description and verifying the changes are saved.

### Implementation for User Story 3

- [x] T032 [P] [US3] Implement `get_task_by_id(task_id: int) -> dict | None` in src/task_manager.py
- [x] T033 [P] [US3] Implement `update_task(task_id: int, title: str | None, description: str | None) -> dict` in src/task_manager.py
- [x] T034 [US3] Add task ID validation in src/task_manager.py
- [x] T035 [US3] Add field validation for updates in src/task_manager.py
- [x] T036 [US3] Implement `get_task_id() -> int` in src/ui.py
- [x] T037 [US3] Create menu option "Update Task" in src/ui.py
- [x] T038 [US3] Implement update task handler in src/main.py
- [x] T039 [US3] Add type hints and docstrings to all functions

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Mark Complete/Incomplete (Priority: P3)

**Goal**: Enable users to toggle task completion status so they can track which tasks they have completed

**Independent Test**: Can be fully tested by toggling a task's status and verifying the status indicator changes in the task list.

### Implementation for User Story 4

- [x] T040 [P] [US4] Implement `toggle_complete(task_id: int) -> dict` in src/task_manager.py
- [x] T041 [US4] Add completion status validation in src/task_manager.py
- [x] T042 [US4] Create menu option "Mark Complete/Incomplete" in src/ui.py
- [x] T043 [US4] Implement mark complete handler in src/main.py
- [x] T044 [US4] Add type hints and docstrings to all functions

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P4)

**Goal**: Enable users to remove tasks from the list so they can clean up completed or unwanted tasks

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list.

### Implementation for User Story 5

- [x] T045 [P] [US5] Implement `delete_task(task_id: int) -> bool` in src/task_manager.py
- [x] T046 [US5] Add task existence validation in src/task_manager.py
- [x] T047 [US5] Implement `confirm_action(message: str) -> bool` in src/ui.py
- [x] T048 [US5] Create menu option "Delete Task" in src/ui.py
- [x] T049 [US5] Implement delete task handler in src/main.py
- [x] T050 [US5] Add confirmation prompt for deletion in src/ui.py
- [x] T051 [US5] Add type hints and docstrings to all functions

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Main Menu Integration & Navigation (Priority: P1)

**Goal**: Implement complete main menu with all options and proper navigation flow

### Implementation for Main Menu

- [x] T052 [P] Implement complete `display_menu() -> None` in src/ui.py
- [x] T053 [P] Implement `get_menu_choice() -> int` with input validation in src/ui.py
- [x] T054 [P] Implement menu choice routing in src/main.py
- [x] T055 [P] Implement error message display in src/ui.py
- [x] T056 [P] Implement success message display in src/ui.py
- [x] T057 [P] Implement proper return to menu after each operation in src/main.py
- [x] T058 [P] Add menu navigation validation in src/main.py
- [x] T059 [P] Add graceful exit functionality in src/main.py
- [x] T060 Add type hints and docstrings to all functions

**Checkpoint**: Complete application flow with all features integrated

---

## Phase 9: Error Handling & Edge Cases (Priority: P2)

**Goal**: Handle all error conditions and edge cases as specified

### Implementation for Error Handling

- [x] T061 [P] Handle empty/whitespace title validation (US1 - Scenario 2)
- [x] T062 [P] Handle invalid menu choices (not 1-6)
- [x] T063 [P] Handle non-numeric task ID input
- [x] T064 [P] Handle invalid task ID (non-existent task)
- [x] T065 [P] Handle empty task list operations (US2 - Scenario 2)
- [x] T066 [P] Handle cancelled deletion after confirmation prompt
- [x] T067 [P] Handle title exceeding 200 characters
- [x] T068 [P] Handle description exceeding 1000 characters
- [x] T069 [P] Add comprehensive try-except blocks around all user input
- [x] T070 Add type hints and docstrings to all functions

**Checkpoint**: All error conditions handled gracefully

---

## Phase 10: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T071 [P] Create comprehensive README.md with setup and usage instructions
- [x] T072 [P] Create CLAUDE.md with development guidelines
- [x] T073 [P] Verify .gitignore excludes .venv/, __pycache__/, *.pyc
- [x] T074 [P] Create pyproject.toml for UV configuration
- [x] T075 [P] Create .python-version file with 3.13
- [x] T076 [P] Code cleanup and refactoring
- [x] T077 [P] Performance optimization across all stories
- [x] T078 [P] Security hardening (input sanitization)
- [x] T079 [P] Run quickstart validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Main Menu Integration (Phase 8)**: Depends on all core user stories being implemented
- **Error Handling (Phase 9)**: Depends on all core functionality being implemented
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 5 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. Complete Phase 8: Main Menu Integration for US1
5. **STOP and VALIDATE**: Test User Story 1 independently
6. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
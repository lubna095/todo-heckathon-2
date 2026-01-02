---

description: "Task list for feature implementation"
---

# Tasks: Phase 1 - Python CLI Todo App

**Input**: Design documents from `/specs/phase1-console/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Organization**: Tasks are grouped by logical phases of development.

## Format: `[ID] [P?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

## Path Conventions

- Paths shown below assume single project structure as defined in `plan.md`.

## Phase 1: Setup

**Purpose**: Project initialization and basic structure.

- [ ] T001 Create project directories: `src/models`, `src/services`, `src/cli`, `src/data`, `tests/services`, `tests/models`
- [ ] T002 Create empty Python files with basic structure: `src/models/__init__.py`, `src/models/task.py`, `src/services/__init__.py`, `src/services/task_service.py`, `src/cli/main.py`, `src/data/__init__.py`, `tests/__init__.py`, `tests/services/__init__.py`, `tests/services/test_task_service.py`, `tests/models/__init__.py`, `tests/models/test_task.py`
- [ ] T003 Initialize `pytest` configuration in `pyproject.toml` or `pytest.ini`.
- [ ] T004 Create a `README.md` file with basic project information.
- [ ] T005 Create a `.gitignore` file to exclude common Python artifacts (`__pycache__`, `.pytest_cache`, `*.pyc`).

---

## Phase 2: Models

**Purpose**: Define the data structures for the application.

- [ ] T006 Implement the `Task` data class in `src/models/task.py` with attributes: `id: int`, `description: str`, and `completed: bool`.
- [ ] T007 [P] Write a unit test in `tests/models/test_task.py` to verify the `Task` model can be created with correct types and default values.
- [ ] T008 In `src/data/__init__.py`, initialize an in-memory dictionary `tasks: dict[int, Task] = {}` and a counter `next_id: int = 1` to store tasks.

---

## Phase 3: Services (with Tests)

**Purpose**: Implement the business logic for the application and ensure it is well-tested.

### Tests
- [ ] T009 [P] In `tests/services/test_task_service.py`, write a test for adding a task.
- [ ] T010 [P] In `tests/services/test_task_service.py`, write a test for getting all tasks.
- [ ] T011 [P] In `tests/services/test_task_service.py`, write a test for updating a task's description.
- [ ] T012 [P] In `tests/services/test_task_service.py`, write a test for marking a task as complete.
- [ ] T013 [P] In `tests/services/test_task_service.py`, write a test for deleting a task.
- [ ] T014 [P] In `tests/services/test_task_service.py`, write a test for trying to access a non-existent task.

### Implementation
- [ ] T015 Implement the `TaskService` class in `src/services/task_service.py`.
- [ ] T016 Implement the `add_task(description: str) -> Task` method in the `TaskService`.
- [ ] T017 Implement the `get_all_tasks() -> list[Task]` method in the `TaskService`.
- [ ] T018 Implement the `get_task_by_id(task_id: int) -> Task | None` method in the `TaskService`.
- [ ] T019 Implement the `update_task(task_id: int, description: str) -> Task | None` method in the `TaskService`.
- [ ] T020 Implement the `mark_task_as_complete(task_id: int) -> Task | None` method in the `TaskService`.
- [ ] T021 Implement the `delete_task(task_id: int) -> bool` method in the `TaskService`.

---

## Phase 4: CLI

**Purpose**: Create the command-line interface for users to interact with the application.

- [ ] T022 In `src/cli/main.py`, set up command-line argument parsing using `argparse` or `click`.
- [ ] T023 Implement the `add` command, which takes a description and calls the `TaskService.add_task` method.
- [ ] T024 Implement the `list` command, which calls `TaskService.get_all_tasks` and prints the tasks in a user-friendly format.
- [ ] T025 Implement the `update` command, which takes a task ID and a new description, and calls `TaskService.update_task`.
- [ ] T026 Implement the `complete` command, which takes a task ID and calls `TaskService.mark_task_as_complete`.
- [ ] T027 Implement the `delete` command, which takes a task ID and calls `TaskService.delete_task`.
- [ ] T028 Add user-friendly output messages for all CLI commands (e.g., "Task added successfully.", "Task not found.").
- [ ] T029 Implement help messages for all commands.
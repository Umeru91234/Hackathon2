---
description: "Task list template for feature implementation"
---

# Tasks: Todo In-Memory Python Console Application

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
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan
- [X] T002 [P] Initialize Python project with pyproject.toml
- [X] T003 [P] Create src/ directory structure: models/, services/, cli/, lib/
- [X] T004 [P] Create tests/ directory structure: unit/, integration/

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T005 Create Task model in src/models/task.py
- [X] T006 [P] Create in-memory store implementation in src/lib/store.py
- [X] T007 [P] Create todo service base in src/services/todo_service.py
- [X] T008 Create main application entry point in main.py
- [X] T009 Create CLI interface base in src/cli/todo_cli.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create a todo list by adding tasks and viewing them in the console application

**Independent Test**: The user can start the application, add multiple tasks, and view the complete list of tasks. The application demonstrates the fundamental todo functionality without requiring other features.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US1] Create unit test for adding tasks in tests/unit/models/test_task.py
- [X] T011 [P] [US1] Create unit test for viewing tasks in tests/unit/services/test_todo_service.py
- [X] T012 [P] [US1] Create integration test for add/view workflow in tests/integration/test_todo_app.py

### Implementation for User Story 1

- [X] T013 [P] [US1] Implement Task model with id, description, completed fields in src/models/task.py
- [X] T014 [US1] Implement add_task method in src/services/todo_service.py
- [X] T015 [US1] Implement get_all_tasks method in src/services/todo_service.py
- [X] T016 [US1] Implement add task command in src/cli/todo_cli.py
- [X] T017 [US1] Implement view tasks command in src/cli/todo_cli.py
- [X] T018 [US1] Integrate add/view functionality with main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - Update and Delete Tasks (Priority: P2)

**Goal**: Enable users to modify existing tasks or remove tasks they no longer need from their todo list

**Independent Test**: The user can add tasks, then update or delete specific tasks by referencing them with unique identifiers, with changes reflected in subsequent views.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T019 [P] [US2] Create unit test for updating tasks in tests/unit/services/test_todo_service.py
- [X] T020 [P] [US2] Create unit test for deleting tasks in tests/unit/services/test_todo_service.py

### Implementation for User Story 2

- [X] T021 [P] [US2] Implement update_task method in src/services/todo_service.py
- [X] T022 [P] [US2] Implement delete_task method in src/services/todo_service.py
- [X] T023 [US2] Implement update task command in src/cli/todo_cli.py
- [X] T024 [US2] Implement delete task command in src/cli/todo_cli.py
- [X] T025 [US2] Integrate update/delete functionality with main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Mark Tasks as Complete (Priority: P3)

**Goal**: Enable users to mark tasks as completed to track their progress and distinguish between pending and completed tasks

**Independent Test**: The user can add tasks, mark specific tasks as complete, and view tasks with their completion status clearly indicated.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T026 [P] [US3] Create unit test for marking tasks complete in tests/unit/services/test_todo_service.py

### Implementation for User Story 3

- [X] T027 [P] [US3] Implement mark_task_complete method in src/services/todo_service.py
- [X] T028 [US3] Implement mark task complete command in src/cli/todo_cli.py
- [X] T029 [US3] Update view tasks to show completion status in src/cli/todo_cli.py
- [X] T030 [US3] Integrate mark complete functionality with main.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T031 [P] Add error handling for invalid commands in src/cli/todo_cli.py
- [X] T032 [P] Add validation for empty task descriptions in src/services/todo_service.py
- [X] T033 Add help command implementation in src/cli/todo_cli.py
- [X] T034 [P] Add README.md with usage instructions
- [X] T035 Add proper error messages for edge cases in src/cli/todo_cli.py
- [X] T036 Run quickstart validation and update documentation

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Create unit test for adding tasks in tests/unit/models/test_task.py"
Task: "Create unit test for viewing tasks in tests/unit/services/test_todo_service.py"

# Launch all models for User Story 1 together:
Task: "Implement Task model with id, description, completed fields in src/models/task.py"
```

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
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
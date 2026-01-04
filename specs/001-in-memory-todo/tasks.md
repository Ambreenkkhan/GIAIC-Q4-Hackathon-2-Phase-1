---
description: "Task list for In-Memory Todo Console Application"
---

# Tasks: In-Memory Todo Console Application

**Input**: Design documents from `/specs/001-in-memory-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan with src/, tests/ directories
- [x] T002 [P] Initialize Python project with requirements.txt and README.md
- [x] T003 [P] Setup pytest configuration for testing

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T004 Create base models directory src/models/
- [x] T005 [P] Create services directory src/services/
- [x] T006 [P] Create CLI directory src/cli/
- [x] T007 Create tests directories tests/unit/, tests/integration/
- [x] T008 Setup basic application entry point structure in src/main.py
- [x] T009 Create base TodoTask model skeleton in src/models/todo_task.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Todo Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo tasks to their in-memory todo list

**Independent Test**: Can be fully tested by running the application and entering a command to add a task, then verifying the task appears in the list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T010 [P] [US1] Unit test for TodoTask model validation in tests/unit/models/test_todo_task.py
- [x] T011 [P] [US1] Unit test for TodoList service add_task operation in tests/unit/services/test_todo_list_service.py

### Implementation for User Story 1

- [x] T012 [P] [US1] Create TodoTask model with id, description, completed properties in src/models/todo_task.py
- [x] T013 [P] [US1] Implement TodoTask validation (500 char limit) in src/models/todo_task.py
- [x] T014 [US1] Create TodoListService with in-memory storage in src/services/todo_list_service.py
- [x] T015 [US1] Implement add_task method in src/services/todo_list_service.py
- [x] T016 [US1] Create command handler for add functionality in src/cli/command_handler.py
- [x] T017 [US1] Integrate add command with TodoListService in src/cli/command_handler.py
- [x] T018 [US1] Add basic console input/output for add command in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Delete Todo Task (Priority: P2)

**Goal**: Enable users to delete completed or unwanted todo tasks from their list

**Independent Test**: Can be fully tested by running the application, adding a task, then entering a command to delete that task, and verifying it's no longer in the list.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T019 [P] [US2] Unit test for TodoList delete_task operation in tests/unit/services/test_todo_list_service.py
- [x] T020 [P] [US2] Test for delete from empty list edge case in tests/unit/services/test_todo_list_service.py

### Implementation for User Story 2

- [x] T021 [US2] Implement delete_task method in src/services/todo_list_service.py
- [x] T022 [US2] Add bounds checking for delete operation in src/services/todo_list_service.py
- [x] T023 [US2] Create command handler for delete functionality in src/cli/command_handler.py
- [x] T024 [US2] Integrate delete command with TodoListService in src/cli/command_handler.py
- [x] T025 [US2] Add console input/output for delete command in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - View Todo List (Priority: P3)

**Goal**: Enable users to view all their current todo tasks

**Independent Test**: Can be fully tested by running the application, adding tasks, then entering a command to view the list, and verifying all tasks are displayed correctly.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T026 [P] [US3] Unit test for TodoList list_tasks operation in tests/unit/services/test_todo_list_service.py
- [x] T027 [P] [US3] Test for empty list display in tests/unit/services/test_todo_list_service.py

### Implementation for User Story 3

- [x] T028 [US3] Implement list_tasks method in src/services/todo_list_service.py
- [x] T029 [US3] Create command handler for list/view functionality in src/cli/command_handler.py
- [x] T030 [US3] Integrate list command with TodoListService in src/cli/command_handler.py
- [x] T031 [US3] Add console output formatting for task display in src/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Error Handling and Edge Cases

**Goal**: Implement comprehensive error handling and address edge cases identified in the specification

- [x] T032 [P] Implement maximum capacity validation (1000 tasks) in src/services/todo_list_service.py
- [x] T033 [P] Add error handling for invalid delete positions in src/services/todo_list_service.py
- [x] T034 Add error message formatting in src/cli/command_handler.py
- [x] T035 Handle special characters in task descriptions in src/models/todo_task.py
- [x] T036 Add comprehensive input validation in src/cli/command_handler.py

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T037 [P] Documentation updates in README.md
- [x] T038 Code cleanup and refactoring
- [x] T039 Performance optimization for large task lists (up to 1000 tasks)
- [x] T040 [P] Additional unit tests in tests/unit/
- [x] T041 Security hardening (input sanitization)
- [x] T042 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Error Handling (Phase 6)**: Depends on all user stories being complete
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before CLI components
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
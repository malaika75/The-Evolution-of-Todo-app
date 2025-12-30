---
id: 4
title: Create Implementation Tasks
stage: tasks
date: 2025-12-30
surface: agent
model: qwen3-coder-plus
feature: todo-console-app
branch: 001-todo-console-app
user: Claude Code
command: sp.tasks
labels: [tasks, implementation, python, todo-app]
links:
  spec: specs/001-todo-console-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-console-app/tasks.md
tests:
---

## Prompt

sp.tasks

## Response snapshot

---
description: "Task list template for feature implementation"
---

# Tasks: In-Memory Todo Console Application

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

- [ ] T001 Create project structure per implementation plan
- [ ] T002 Initialize Python project with proper directory structure
- [ ] T003 [P] Create src directory and basic file structure

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create Task model class in src/task.py
- [ ] T005 Create TodoManager class in src/todo_manager.py
- [ ] T006 Implement in-memory storage structure in TodoManager
- [ ] T007 Create main application entry point in src/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add a Task (Priority: P1) 🎯 MVP

**Goal**: User can add new tasks with title and optional description

**Independent Test**: User can add a task with title and optional description, and see it appear in the task list

### Implementation for User Story 1

- [ ] T008 [P] [US1] Implement Task class with id, title, description, completed attributes in src/task.py
- [ ] T009 [P] [US1] Add validation for title (1-200 chars) and description (0-1000 chars) in Task class
- [ ] T010 [US1] Implement add_task method in TodoManager class in src/todo_manager.py
- [ ] T011 [US1] Implement auto-increment ID logic in TodoManager
- [ ] T012 [US1] Implement add task functionality in main.py CLI menu
- [ ] T013 [US1] Add user input handling for title and description in main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Tasks (Priority: P1)

**Goal**: User can see all their tasks with ID, title, and completion status

**Independent Test**: User can view all tasks with proper formatting and status indicators

### Implementation for User Story 2

- [ ] T014 [P] [US2] Implement list_tasks method in TodoManager class in src/todo_manager.py
- [ ] T015 [US2] Implement view tasks functionality in main.py CLI menu
- [ ] T016 [US2] Format task display with ID, title, and completion status in main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 5 - Mark Task Complete/Incomplete (Priority: P1)

**Goal**: User can toggle a task's completion status

**Independent Test**: User can toggle task completion status by ID, with appropriate error handling

### Implementation for User Story 5

- [ ] T017 [P] [US5] Implement toggle_task_completion method in TodoManager class in src/todo_manager.py
- [ ] T018 [US5] Implement get_task_by_id method in TodoManager class in src/todo_manager.py
- [ ] T019 [US5] Implement mark task complete/incomplete functionality in main.py CLI menu

**Checkpoint**: At this point, User Stories 1, 2, AND 5 should all work independently

---

## Phase 6: User Story 3 - Update Task (Priority: P2)

**Goal**: User can modify an existing task's title and/or description

**Independent Test**: User can update task title and description by ID, with appropriate error handling

### Implementation for User Story 3

- [ ] T020 [P] [US3] Implement update_task method in TodoManager class in src/todo_manager.py
- [ ] T021 [US3] Implement update task functionality in main.py CLI menu
- [ ] T022 [US3] Add user input handling for new title and description in main.py

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 5 should all work independently

---

## Phase 7: User Story 4 - Delete Task (Priority: P2)

**Goal**: User can remove a task

**Independent Test**: User can delete a task by ID, with appropriate error handling

### Implementation for User Story 4

- [ ] T023 [P] [US4] Implement delete_task method in TodoManager class in src/todo_manager.py
- [ ] T024 [US4] Implement delete task functionality in main.py CLI menu
- [ ] T025 [US4] Add confirmation prompt for task deletion in main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T026 [P] Add proper error handling for invalid task IDs across all operations
- [ ] T027 [P] Add input validation and user-friendly error messages
- [ ] T028 [P] Implement CLI menu loop with exit functionality
- [ ] T029 [P] Add documentation and comments to all functions
- [ ] T030 [P] Refactor code for better readability and maintainability
- [ ] T031 [P] Run quickstart validation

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 5 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel by different developers
- All models within a story marked [P] can run in parallel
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
4. Add User Story 5 → Test independently → Deploy/Demo
5. Add User Story 3 → Test independently → Deploy/Demo
6. Add User Story 4 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 5
   - Developer D: User Story 3
   - Developer E: User Story 4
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

## Outcome

- ✅ Impact: Created comprehensive task list for Todo Console Application implementation
- 🧪 Tests: N/A (task generation phase)
- 📁 Files: Created tasks.md with 31 tasks organized by user story
- 🔁 Next prompts: Ready for implementation using the generated tasks
- 🧠 Reflection: Tasks are properly organized by user story with dependencies and parallel execution opportunities identified

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin implementation of tasks
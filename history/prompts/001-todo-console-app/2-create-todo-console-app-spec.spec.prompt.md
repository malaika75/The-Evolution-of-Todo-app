---
id: 2
title: Create Todo Console App Spec
stage: spec
date: 2025-12-30
surface: agent
model: qwen3-coder-plus
feature: todo-console-app
branch: 001-todo-console-app
user: Claude Code
command: sp.specify
labels: [specification, todo-app, console-app, python]
links:
  spec: specs/001-todo-console-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-console-app/spec.md
 - specs/001-todo-console-app/checklists/requirements.md
 - history/prompts/001-todo-console-app/
tests:
---

## Prompt

# Phase I Specification: In-Memory Todo Console Application

## Phase Goal
Build a command-line Todo application using Python that stores all data in memory.
The purpose of this phase is to practice spec-driven development using Claude Code
and Spec-Kit Plus without writing any manual code.

This is Phase I of the "Evolution of Todo" project.

---

## Constraints
- Code MUST be generated only by Claude Code
- No manual coding is allowed
- Data must be stored in memory only (no files, no database)
- Follow clean code principles and modular structure

---

## Functional Requirements

### Task Model
Each task must have:
- id (integer, auto-increment)
- title (string, required)
- description (string, optional)
- completed (boolean, default false)

---

### Core Features

#### 1. Add Task
- User can add a new task
- Title is mandatory
- Description is optional
- Task gets a unique ID

#### 2. View Tasks
- Display all tasks
- Show:
  - ID
  - Title
  - Completion status (Completed / Pending)

#### 3. Update Task
- Update task title and/or description using task ID
- If task ID does not exist, show a clear error message

#### 4. Delete Task
- Delete a task using task ID
- If task ID does not exist, show a clear error message

#### 5. Mark Task as Complete / Incomplete
- Toggle completion status using task ID

---

## CLI Behavior
- Program runs in terminal
- Show a simple text menu:
  1. Add task
  2. View tasks
  3. Update task
  4. Delete task
  5. Mark task complete/incomplete
  6. Exit
- User selects actions via input
- Program loops until user chooses Exit

---

## Project Structure

/src
  ├── main.py          # Entry point
  ├── task.py          # Task model
  └── todo_manager.py  # Business logic

---

## Acceptance Criteria
- All five core features work correctly
- Tasks persist during runtime
- Clear and user-friendly console output
- Code is readable, modular, and well-structured

---

## Deliverables
- Working console-based Todo application
- Clean project structure under /src
- README.md w

## Response snapshot

# Feature Specification: In-Memory Todo Console Application

**Feature Branch**: `001-todo-console-app`
**Created**: 2025-12-30
**Status**: Draft
**Input**: User description: "# Phase I Specification: In-Memory Todo Console Application

## Phase Goal
Build a command-line Todo application using Python that stores all data in memory.
The purpose of this phase is to practice spec-driven development using Claude Code
and Spec-Kit Plus without writing any manual code.

This is Phase I of the \"Evolution of Todo\" project.

---

## Constraints
- Code MUST be generated only by Claude Code
- No manual coding is allowed
- Data must be stored in memory only (no files, no database)
- Follow clean code principles and modular structure

---

## Functional Requirements

### Task Model
Each task must have:
- id (integer, auto-increment)
- title (string, required)
- description (string, optional)
- completed (boolean, default false)

---

### Core Features

#### 1. Add Task
- User can add a new task
- Title is mandatory
- Description is optional
- Task gets a unique ID

#### 2. View Tasks
- Display all tasks
- Show:
  - ID
  - Title
  - Completion status (Completed / Pending)

#### 3. Update Task
- Update task title and/or description using task ID
- If task ID does not exist, show a clear error message

#### 4. Delete Task
- Delete a task using task ID
- If task ID does not exist, show a clear error message

#### 5. Mark Task as Complete / Incomplete
- Toggle completion status using task ID

---

## CLI Behavior
- Program runs in terminal
- Show a simple text menu:
  1. Add task
  2. View tasks
  3. Update task
  4. Delete task
  5. Mark task complete/incomplete
  6. Exit
- User selects actions via input
- Program loops until user chooses Exit

---

## Project Structure

/src
  ├── main.py          # Entry point
  ├── task.py          # Task model
  └── todo_manager.py  # Business logic

---

## Acceptance Criteria
- All five core features work correctly
- Tasks persist during runtime
- Clear and user-friendly console output
- Code is readable, modular, and well-structured

---

## Deliverables
- Working console-based Todo application
- Clean project structure under /src
- README.md w"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add a Task (Priority: P1)

User wants to add a new task to their todo list.
- User selects "Add task" from the menu
- User enters a title (required)
- User optionally enters a description
- System creates a new task with a unique ID and default incomplete status
- System confirms task creation

**Why this priority**: Basic functionality needed for the core purpose of a todo app

**Independent Test**: User can add a task with title and optional description, and see it appear in the task list

**Acceptance Scenarios**:
1. Given user is at the main menu, When user selects "Add task" and enters valid title, Then new task appears in task list with unique ID and incomplete status
2. Given user is adding a task, When user enters title and optional description, Then task is created with both title and description saved

---

### User Story 2 - View Tasks (Priority: P1)

User wants to see all their tasks.
- User selects "View tasks" from the menu
- System displays all tasks with ID, title, and completion status
- System shows clear indication of completed vs pending tasks

**Why this priority**: Essential for users to see their tasks

**Independent Test**: User can view all tasks with proper formatting and status indicators

**Acceptance Scenarios**:
1. Given user has multiple tasks, When user selects "View tasks", Then all tasks are displayed with ID, title, and completion status
2. Given user has completed and pending tasks, When user views tasks, Then clear visual distinction shows which tasks are completed vs pending

---

### User Story 3 - Update Task (Priority: P2)

User wants to modify an existing task.
- User selects "Update task" from the menu
- User enters task ID
- User enters new title and/or description
- System updates the task if it exists
- System shows error if task ID doesn't exist

**Why this priority**: Important for correcting mistakes or updating task details

**Independent Test**: User can update task title and description by ID, with appropriate error handling

**Acceptance Scenarios**:
1. Given user wants to update a task, When user provides valid task ID and new details, Then task is updated with new information
2. Given user provides invalid task ID, When user tries to update task, Then system shows clear error message

---

### User Story 4 - Delete Task (Priority: P2)

User wants to remove a task.
- User selects "Delete task" from the menu
- User enters task ID
- System deletes the task if it exists
- System shows error if task ID doesn't exist

**Why this priority**: Basic management functionality for task lifecycle

**Independent Test**: User can delete a task by ID, with appropriate error handling

**Acceptance Scenarios**:
1. Given user wants to delete a task, When user provides valid task ID, Then task is removed from the system
2. Given user provides invalid task ID, When user tries to delete task, Then system shows clear error message

---

### User Story 5 - Mark Task Complete/Incomplete (Priority: P1)

User wants to toggle a task's completion status.
- User selects "Mark task complete/incomplete" from the menu
- User enters task ID
- System toggles the completion status if task exists
- System shows error if task ID doesn't exist

**Why this priority**: Core functionality for tracking task completion

**Independent Test**: User can toggle task completion status by ID, with appropriate error handling

**Acceptance Scenarios**:
1. Given user wants to change task status, When user provides valid task ID, Then task completion status is toggled
2. Given user provides invalid task ID, When user tries to change status, Then system shows clear error message

---

### Edge Cases

- What happens when user enters invalid input for task ID? (should show error)
- How does system handle empty or very long titles/descriptions? (should validate)
- What if user tries to update/delete/view a non-existent task? (should show clear error)

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST store all data in memory only (no files, no database)
- **FR-002**: System MUST provide a command-line interface with numbered menu options
- **FR-003**: System MUST allow users to add tasks with mandatory title and optional description
- **FR-004**: System MUST assign unique auto-incrementing IDs to tasks
- **FR-005**: System MUST display all tasks with ID, title, and completion status
- **FR-006**: System MUST allow users to update task title and/or description by ID
- **FR-007**: System MUST allow users to delete tasks by ID
- **FR-008**: System MUST allow users to toggle task completion status by ID
- **FR-009**: System MUST show clear error messages when invalid task IDs are provided
- **FR-010**: System MUST maintain task data during runtime session
- **FR-011**: System MUST provide a way to exit the application
- **FR-012**: Task model MUST include id (integer, auto-increment), title (string, required), description (string, optional), completed (boolean, default false)

### Key Entities

- **Task**: Represents a todo item with id (integer, auto-increment), title (string, required), description (string, optional), completed (boolean, default false)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task in under 30 seconds with clear confirmation
- **SC-002**: Users can view all tasks with clear display of ID, title, and completion status
- **SC-003**: Users can update task details by ID with appropriate error handling for invalid IDs
- **SC-004**: Users can delete tasks by ID with appropriate error handling for invalid IDs
- **SC-005**: Users can toggle task completion status by ID with appropriate error handling for invalid IDs
- **SC-006**: Users can complete a full task lifecycle (add, view, update, mark complete, delete) in a single session
- **SC-007**: System provides clear error messages when invalid task IDs are used (95% user success rate in identifying the issue)
- **SC-008**: All data persists during the runtime session and is accessible through all operations

## Outcome

- ✅ Impact: Created comprehensive specification for the In-Memory Todo Console Application
- 🧪 Tests: N/A (specification phase)
- 📁 Files: Created spec.md and requirements checklist
- 🔁 Next prompts: Ready for /sp.plan to create implementation plan
- 🧠 Reflection: Specification covers all required functionality with clear user stories, requirements, and success criteria

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin implementation planning
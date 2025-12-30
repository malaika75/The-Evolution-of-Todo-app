---
id: 1
title: Update Todo App Constitution
stage: constitution
date: 2025-12-30
surface: agent
model: qwen3-coder-plus
feature: none
branch: master
user: Claude Code
command: sp.constitution
labels: [constitution, todo-app, spec-driven-development]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
---

## Prompt

# Phase I: Todo In-Memory Python Console App Constitution

## Project Overview
This is Phase I of "The Evolution of Todo" project.
Goal: Build a CLI Todo application that stores tasks in memory using spec-driven development.

## Features
1. **Add Task**
   - User can create a new todo item.
   - Task includes title (1-200 characters) and optional description (max 1000 characters).

2. **Delete Task**
   - User can delete a task by ID.

3. **Update Task**
   - User can update task details (title, description).

4. **View Task List**
   - Display all tasks with ID, title, status (completed/incomplete), creation time.

5. **Mark as Complete**
   - Toggle task completion status (complete/incomplete).

## Constraints
- Use **Spec-Driven Development** only.
- Do **not write manual code**; Claude Code must generate implementation.
- Store all data **in memory** (no database yet).
- Follow clean Python code practices.
- CLI interface must be user-friendly.

## Deliverables
- Python source code: `src/main.py`
- Spec

## Response snapshot

# Todo In-Memory Python Console App Constitution

## Core Principles

### Spec-Driven Development First
All development must follow spec-driven development methodology; No manual code writing without prior specification; Every feature must be specified before implementation; Implementation must strictly adhere to the spec.

### In-Memory Data Storage
All data must be stored in memory (no database); Data persistence is out of scope for Phase I; Memory-based storage ensures simplicity for initial implementation.

### CLI User Interface
Application must provide a user-friendly command-line interface; All functionality accessible through CLI commands; Clean, intuitive command structure required.

### Task Management Core
Core functionality must include add, delete, update, view, and complete task operations; All operations must maintain data integrity; Proper validation for task fields required.

### Clean Python Code Practices
Follow Python best practices and coding standards; Code must be readable, maintainable, and well-structured; Proper error handling and validation required.

### Testable Implementation
Code must be structured to allow for easy testing; Unit tests should be possible for all major functions; Implementation must support verification of all requirements.

## Feature Constraints
Tasks must have title (1-200 characters) and optional description (max 1000 characters); Each task has ID, title, status (completed/incomplete), and creation time; All data stored in memory only (no database for Phase I).

## Development Workflow
Follow Spec-Driven Development process using the /sp.* commands; All implementation must be generated through Claude Code; No manual code writing allowed without prior specification.

## Governance
This constitution governs all development activities; All PRs must verify compliance with these principles; Amendments require explicit documentation and approval; Version follows semantic versioning based on changes to principles.

**Version**: 1.0.0 | **Ratified**: 2025-12-30 | **Last Amended**: 2025-12-30

## Outcome

- ✅ Impact: Created initial constitution for Todo In-Memory Python Console App project
- 🧪 Tests: N/A
- 📁 Files: Updated .specify/memory/constitution.md with project-specific principles
- 🔁 Next prompts: Can proceed with /sp.specify to create feature specification
- 🧠 Reflection: Constitution aligns with spec-driven development approach and project constraints

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
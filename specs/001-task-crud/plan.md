# Implementation Plan: Task CRUD Operations with JWT Authentication

**Branch**: `001-task-crud` | **Date**: 2026-02-08 | **Spec**: [task-crud spec](../001-task-crud/spec.md), [auth spec](../001-user-auth/spec.md)
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of Task CRUD operations with integrated JWT authentication following the constitution's requirements. The system will enforce user isolation through JWT token validation on all protected endpoints, ensuring users can only access their own tasks. The backend will use FastAPI with SQLModel for data persistence in Neon Serverless PostgreSQL, while the frontend will leverage Next.js with Better Auth for JWT handling.

## Technical Context

**Language/Version**: Python 3.12+ (backend), TypeScript 5+ (frontend)
**Primary Dependencies**: FastAPI (backend), Next.js 16+ with App Router (frontend), SQLModel (models), Better Auth (frontend authentication)
**Storage**: Neon Serverless PostgreSQL via DATABASE_URL environment variable
**Testing**: pytest (backend), Jest/React Testing Library (frontend)
**Target Platform**: Web application (browser-based)
**Project Type**: Web application (monorepo with separate frontend/backend)
**Performance Goals**: Handle 10,000 tasks per user, serve 10,000 concurrent users, API response time <200ms p95
**Constraints**: <200ms p95 API response time, JWT token validation on all protected endpoints, user isolation enforcement
**Scale/Scope**: Support 10,000 concurrent users, 10,000 tasks per user, 99% uptime for authentication services

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [X] Monorepo structure: /frontend, /backend, /specs - COMPLIANT
- [X] All API endpoints under /api/ - COMPLIANT
- [X] Every endpoint enforces user ownership via JWT + user_id in path - COMPLIANT
- [X] Return 401 Unauthorized if no/invalid token - COMPLIANT
- [X] Return 403 Forbidden if user tries to access/modify another user's task - COMPLIANT
- [X] Database: SQLModel models, automatic tables via metadata.create_all() - COMPLIANT
- [X] No raw SQL unless absolutely necessary - COMPLIANT
- [X] JWT tokens must be verified on every protected request - COMPLIANT
- [X] Shared secret (BETTER_AUTH_SECRET) in both frontend and backend .env - COMPLIANT
- [X] User tasks MUST be filtered by authenticated user_id - COMPLIANT
- [X] No global/admin endpoints that bypass user isolation - COMPLIANT

## Project Structure

### Documentation (this feature)

```text
specs/001-task-crud/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py          # User model with authentication fields
│   │   └── task.py          # Task model with user relationship
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth.py          # JWT validation service
│   │   └── task_service.py  # Task CRUD operations with user validation
│   ├── api/
│   │   ├── __init__.py
│   │   ├── deps.py          # Dependency injection for JWT validation
│   │   ├── auth.py          # Authentication endpoints
│   │   └── tasks.py         # Task CRUD endpoints with user_id in path
│   └── main.py              # FastAPI application entry point
└── tests/
    ├── unit/
    ├── integration/
    └── contract/

frontend/
├── src/
│   ├── app/
│   │   ├── layout.tsx       # Root layout with auth provider
│   │   ├── page.tsx         # Home page (redirects to dashboard if authenticated)
│   │   ├── dashboard/
│   │   │   ├── page.tsx     # Task dashboard
│   │   │   └── components/
│   │   │       ├── TaskList.tsx      # Component to display user's tasks
│   │   │       ├── TaskForm.tsx      # Component for creating/updating tasks
│   │   │       └── TaskItem.tsx      # Component for individual task display
│   │   ├── auth/
│   │   │   ├── signin/
│   │   │   │   └── page.tsx
│   │   │   ├── signup/
│   │   │   │   └── page.tsx
│   │   │   └── components/
│   │   │       └── ProtectedRoute.tsx # Component to protect routes
│   │   └── api/
│   │       ├── auth.ts       # Auth API client
│   │       └── tasks.ts      # Task API client with JWT headers
│   ├── components/
│   │   └── ui/               # Reusable UI components
│   ├── lib/
│   │   ├── auth.ts           # Auth utilities and context
│   │   └── utils.ts          # General utility functions
│   └── styles/
│       └── globals.css       # Global styles
├── .env.example
├── next.config.js
├── package.json
├── tsconfig.json
└── README.md

specs/
├── 001-user-auth/
├── 001-task-crud/
└── master/
```

**Structure Decision**: Web application structure chosen as the feature requires both frontend (user interface) and backend (API and data persistence) components. The monorepo approach follows the constitution's requirement for /frontend, /backend, /specs structure.

## Phase 1: Design & Contracts

### Data Model (data-model.md)

**User Entity**:
- id: UUID (primary key)
- email: String (unique, required)
- hashed_password: String (required)
- created_at: DateTime (required)
- updated_at: DateTime (required)

**Task Entity**:
- id: UUID (primary key)
- title: String (required, 1-200 characters)
- description: String (optional)
- completed: Boolean (default: false)
- user_id: UUID (foreign key to User, required)
- created_at: DateTime (required)
- updated_at: DateTime (required)

### API Contracts (contracts/)

**Authentication Endpoints**:
- POST /api/auth/signup - Create new user account
- POST /api/auth/signin - Authenticate user and return JWT
- POST /api/auth/signout - Invalidate user session

**Task CRUD Endpoints**:
- GET /api/users/{user_id}/tasks - List user's tasks with optional status filter
- POST /api/users/{user_id}/tasks - Create new task for user
- GET /api/users/{user_id}/tasks/{task_id} - Get specific task
- PUT /api/users/{user_id}/tasks/{task_id} - Update task
- PATCH /api/users/{user_id}/tasks/{task_id}/complete - Mark task as complete/incomplete
- DELETE /api/users/{user_id}/tasks/{task_id} - Delete task

All endpoints except auth endpoints require JWT token validation in Authorization header.

## Phase 2: Implementation Approach

### JWT Integration First
1. Implement JWT validation middleware in FastAPI
2. Create dependency injection for user validation from JWT
3. Set up shared secret (BETTER_AUTH_SECRET) in both frontend and backend
4. Test JWT validation with mock tokens

### Backend Models/Routes Second
1. Implement SQLModel models for User and Task with proper relationships
2. Create task service layer with user isolation enforcement
3. Implement API routes with proper authentication and authorization
4. Add validation for title length (1-200 chars) and other constraints

### Frontend Pages Third
1. Create authentication pages (signup, signin)
2. Implement protected dashboard with task management
3. Integrate with backend API using JWT tokens
4. Add proper error handling for 401/403 responses

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|

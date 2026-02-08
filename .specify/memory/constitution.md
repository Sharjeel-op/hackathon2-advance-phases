# Constitution - Phase II: Todo Full-Stack Web Application

## 1. Project Purpose
Multi-user todo application with persistent storage, authentication, REST API and responsive frontend.

## 2. Non-negotiable Technology Stack
Frontend:
- Next.js 16+ (App Router)
- TypeScript
- Tailwind CSS

Backend:
- Python 3.12+
- FastAPI
- SQLModel (for models and queries)
- Neon Serverless PostgreSQL (via DATABASE_URL env var)

Authentication:
- Better Auth (frontend)
- JWT token validation in FastAPI backend (shared secret via BETTER_AUTH_SECRET)

Tools & Environment:
- UV for Python dependency management
- npm / pnpm / yarn for frontend
- Docker Compose for local dev (optional but recommended)
- Spec-Kit Plus for spec-driven development workflow

## 3. Architectural Rules
- Monorepo structure: /frontend, /backend, /specs
- All API endpoints under /api/
- Every endpoint MUST enforce user ownership via JWT + user_id in path
- Return 401 Unauthorized if no/invalid token
- Return 403 Forbidden if user tries to access/modify another user's task
- Database: SQLModel models, automatic tables via metadata.create_all()
- No raw SQL unless absolutely necessary

## 4. Code Quality Rules
- Strict typing (TypeScript + Python type hints)
- Clean, modular code (single responsibility)
- Follow PEP 8 (backend) and Airbnb/Standard style (frontend)
- Error handling: HTTPException in FastAPI, proper try/catch
- No console.log in production frontend code
- Use environment variables for secrets (never hardcode)

## 5. Security Rules
- JWT tokens must be verified on every protected request
- Shared secret (BETTER_AUTH_SECRET) in both frontend and backend .env
- User tasks MUST be filtered by authenticated user_id
- No global/admin endpoints that bypass user isolation

## 6. Workflow Rules
- Development MUST be spec-driven: constitution → specs → plan → tasks → implement
- No manual code writing outside of Qwen /sp.implement
- Always reference specs with @specs/... notation
- Commit frequently with clear messages
- Test manually after each major implement step

## 7. Out of Scope (for Phase II basic)
- Real-time features (websockets, live updates)
- File attachments on tasks
- Categories, priorities, due dates (unless explicitly added later)
- Mobile apps / native clients
- CI/CD pipelines

This constitution is immutable during Phase II basic implementation.
Any change requires explicit new phase or major version bump.

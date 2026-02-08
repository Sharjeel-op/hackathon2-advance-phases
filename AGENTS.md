# AGENTS.md - Agentic Development for Phase II Todo Full-Stack Web App

This project uses a multi-agent workflow powered by Qwen + Spec-Kit Plus.

Main roles / agents and their primary skills:

1. Spec Agent
   - Creates and refines specification markdown files
   - Defines user stories, acceptance criteria, out-of-scope
   - References tech documentation and best practices

2. Plan Agent
   - Produces technical implementation plans
   - Defines architecture, file structure, sequence of work
   - Identifies risks and key decisions

3. Task Agent
   - Breaks plans into small, ordered, implementable tasks

4. Implement Agent (Coding Agent)
   - Writes actual code in /frontend and /backend folders
   - Follows specs, plans and tasks strictly
   - Handles Next.js App Router, Tailwind, FastAPI, SQLModel, JWT auth, Neon DB

All agents must respect:
- constitution.md rules
- monorepo structure (/frontend, /backend, /specs)
- no manual coding by human — everything via Qwen
- clean code, type safety, security (user isolation via JWT)

Workflow order: specify → plan → tasks → implement (repeat per feature)
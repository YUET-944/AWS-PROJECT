# Development Roadmap: CloudNotes

**Course:** Cloud Computing | **Deadline:** 16 December 2026  
**Document Status:** Phase 1 Complete / Phases 2–8 Planned

---

## Phase Overview

| Phase | Title | Current Status |
|---|---|---|
| Phase 1 | Project Foundation & Documentation | **In Progress / Completing** |
| Phase 2 | Backend Development | Planned |
| Phase 3 | Authentication System | Planned |
| Phase 4 | Notes Management | Planned |
| Phase 5 | Docker & Local Testing | Planned |
| Phase 6 | Cloud Infrastructure & Deployment | Planned |
| Phase 7 | Cloud Security, Backup & Recovery | Planned |
| Phase 8 | Final Submission & Demonstration | Planned |

---

## Phase 1: Project Foundation & Documentation
- **Objectives:** Inspect workspace, establish standardized directory structure, create configuration/deployment placeholders, and author formal project documentation.
- **Deliverables:** `CloudNotes/` directory hierarchy, placeholder files (`config.py`, `run.py`, `requirements.txt`, `Dockerfile`, `docker-compose.yml`, `.env.example`, `.gitignore`), `README.md`, and all 7 documents in `docs/`.
- **Dependencies:** None (initial phase).
- **Completion Criteria:** All required folders, placeholders, and documentation files exist, are mutually consistent, and contain no premature application logic or fabricated claims.

## Phase 2: Backend Development
- **Objectives:** Initialize the Python Flask application factory, configure SQLAlchemy ORM and Flask-Migrate, define core database models (`User`, `Note`), and set up base HTML/Bootstrap 5 templates.
- **Deliverables:** Working Flask app skeleton (`app/__init__.py`, `app/models.py`, `config.py`, `run.py`), pinned `requirements.txt`, base layout template (`app/templates/base.html`), and initial database migration scripts.
- **Dependencies:** Phase 1 approved and complete.
- **Completion Criteria:** Flask application starts locally without errors, connects to PostgreSQL, and creates/migrates `users` and `notes` tables cleanly.

## Phase 3: Authentication System
- **Objectives:** Implement secure user registration, login, logout, password hashing, and session-based route protection.
- **Deliverables:** Authentication blueprint/routes (`register`, `login`, `logout`), password hashing utilities, login/register Bootstrap 5 forms, and `Flask-Login` session integration.
- **Dependencies:** Phase 2 (`User` model and Flask app factory).
- **Completion Criteria:** Users can register, log in, log out, and invalid credentials are rejected; protected routes redirect unauthenticated users; unit tests verify hashing and auth flows.

## Phase 4: Notes Management
- **Objectives:** Implement full CRUD and search functionality for personal notes with strict user-ownership enforcement.
- **Deliverables:** Notes blueprint/routes (list, create, view, edit, delete, search), Bootstrap 5 templates for dashboard and note forms, and ownership authorization checks.
- **Dependencies:** Phase 3 (authenticated user context) and Phase 2 (`Note` model).
- **Completion Criteria:** Authenticated users can create, view, edit, delete, and search only their own notes; unauthorized access to another user's note returns 403/404; feature tests pass.

## Phase 5: Docker & Local Testing
- **Objectives:** Containerize the Flask application with `Dockerfile`, orchestrate Flask + PostgreSQL locally with `docker-compose.yml`, and execute automated tests against the containerized stack.
- **Deliverables:** Production-ready `Dockerfile`, `docker-compose.yml` with PostgreSQL service and volume persistence, and `tests/` suite executed in the local environment.
- **Dependencies:** Phases 2–4 complete.
- **Completion Criteria:** `docker compose up --build` starts Flask and PostgreSQL cleanly; all CRUD, auth, and persistence tests pass locally.

## Phase 6: Cloud Infrastructure & Deployment
- **Objectives:** Provision a free Neon PostgreSQL database, push the repository to GitHub, and deploy the containerized Flask application to Render Free Web Service.
- **Deliverables:** Live Neon PostgreSQL database, GitHub repository, Render Web Service configured with environment variables (`DATABASE_URL`, `SECRET_KEY`), and applied database migrations on Neon.
- **Dependencies:** Phase 5 verified locally.
- **Completion Criteria:** Public Render HTTPS URL loads CloudNotes, users can register/log in/manage notes, and data persists in Neon PostgreSQL across container restarts.

## Phase 7: Cloud Security, Backup & Recovery
- **Objectives:** Harden production security settings (secure cookies, debug disabled, SSL DB connection, secret verification) and execute/verify PostgreSQL backup and restoration workflows.
- **Deliverables:** Verified production security checklist, `pg_dump` backup script/procedure, tested restoration into PostgreSQL using `pg_restore`/`psql`, and updated documentation.
- **Dependencies:** Phase 6 live deployment.
- **Completion Criteria:** Security audit passes with zero hardcoded secrets and `DEBUG=False`; a live backup is captured and successfully restored with verified data integrity.

## Phase 8: Final Submission & Demonstration
- **Objectives:** Perform final end-to-end verification, finalize all documentation and submission checklists, and prepare the live demonstration for course evaluation.
- **Deliverables:** Finalized GitHub repository, verified `docs/submission_checklist.md`, recorded or live walkthrough of cloud deployment, and project submission package before 16 December 2026.
- **Dependencies:** Phases 1–7 complete.
- **Completion Criteria:** All 20-mark rubric items verified, documentation matches actual implementation, and live cloud demo runs reliably.

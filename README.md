# CloudNotes — Cloud-Based Notes Management System

**Course:** Cloud Computing  
**Submission Deadline:** 16 December 2026  
**Project Marks:** 20  
**Current Phase:** Phase 5 — Docker & Local Testing

---

## Project Overview

**CloudNotes** is a cloud-based web application that enables registered users to create, view, edit, delete, search, and securely manage their personal notes from anywhere with an internet connection. The project is designed to demonstrate practical cloud computing principles—containerization, PaaS application hosting, managed cloud databases, environment-based security, and database backup/recovery—using open-source tools and free-tier cloud services.

> **Current Status:** Phases 1–4 (documentation, Flask backend, authentication, and notes management) are implemented and tested. Phase 5 adds Docker and Docker Compose configuration for containerized local development.

---

## Approved Technology Stack

- **Frontend:** HTML5, CSS3, Bootstrap 5
- **Backend:** Python Flask
- **ORM:** SQLAlchemy
- **Database:** PostgreSQL (Local Docker Compose for development; Neon PostgreSQL for cloud)
- **Containerization:** Docker & Docker Compose
- **Cloud Hosting:** Render Free Web Service
- **Cloud Database:** Neon PostgreSQL
- **Version Control:** Git & GitHub

---

## Proposed Architecture

```text
User Browser → Render-hosted Flask Application (Docker) → SQLAlchemy → Neon PostgreSQL
```

- **Local Development:** MacBook (Antigravity IDE) running Flask and a local PostgreSQL container via Docker Compose.
- **Cloud Deployment:** GitHub-integrated Render Free Web Service running the Dockerized Flask application, connected over SSL to a managed Neon PostgreSQL database, with logical backups managed via PostgreSQL utilities (`pg_dump` / `pg_restore`).

---

## Local Docker & Testing Commands

1. **Configure Environment:**
   ```bash
   cp .env.example .env
   # Update SECRET_KEY, POSTGRES_USER, POSTGRES_PASSWORD, and DATABASE_URL in .env
   ```

2. **Build Containers:**
   ```bash
   docker compose build
   ```

3. **Start the Application (Flask + PostgreSQL):**
   ```bash
   docker compose up -d
   ```
   The application will be available at `http://localhost:5001`.

4. **View Container Logs:**
   ```bash
   docker compose logs -f
   ```

5. **Stop Containers:**
   ```bash
   docker compose down
   ```

6. **Run Automated Tests (Local Virtual Environment):**
   ```bash
   .venv/bin/python -m pytest -v
   ```

---

## Documentation Index

| Document | Description |
|---|---|
| [Project Proposal](docs/project_proposal.md) | Formal proposal covering problem statement, objectives, scope, requirements, and deliverables |
| [System Architecture](docs/system_architecture.md) | Three-tier cloud architecture, GitHub/Render integration, backup flow, and local vs. cloud comparison |
| [Requirements Specification](docs/requirements.md) | Detailed functional requirements, non-functional requirements, and technical constraints |
| [Development Roadmap](docs/development_roadmap.md) | Eight-phase execution plan with objectives, deliverables, dependencies, and completion criteria |
| [Cloud Concepts Mapping](docs/cloud_concepts.md) | Practical mapping of Docker, Render, Neon, cloud security, and backup/recovery with current status |
| [Testing Strategy](docs/testing_strategy.md) | Unit, integration, container, cloud, and backup/restore verification plan |
| [Submission Checklist](docs/submission_checklist.md) | Phase-by-phase readiness and final 20-mark submission checklist |

# System Architecture: CloudNotes

**Document Status:** Phase 1 — Architectural Specification (Design only; no application code or cloud resources have been deployed yet.)

---

## 1. Architectural Overview

CloudNotes follows a classic three-tier web application architecture designed for portability between local containerized development and cloud-hosted deployment.

### End-to-End Cloud Request Flow

```text
User Browser (HTTPS)
        │
        ▼
Render Free Web Service (Dockerized Python Flask Application)
        │
        ▼
SQLAlchemy ORM (Database Abstraction & Query Layer)
        │
        ▼
Neon PostgreSQL (Managed Cloud PostgreSQL Database)
```

### Component Responsibilities

1. **User Browser:**
   - Renders HTML5, CSS3, and Bootstrap 5 pages served by Flask.
   - Submits HTTP/HTTPS requests (registration, login, note creation, editing, deletion, search).
   - Stores the authenticated session cookie issued by Flask.

2. **Render-Hosted Flask Application (Containerized via Docker):**
   - Packaged using `Dockerfile` so the Python runtime, system libraries, and Python dependencies are identical in local and cloud environments.
   - Serves server-side Jinja2 templates, enforces authentication and authorization, validates user input, and handles HTTP routing.
   - Reads runtime configuration (`SECRET_KEY`, `DATABASE_URL`, `FLASK_ENV`) exclusively from environment variables.

3. **SQLAlchemy ORM:**
   - Maps Python classes (`User`, `Note`) to PostgreSQL tables.
   - Manages database connections, transactions, and parameterized queries to prevent SQL injection.
   - Supports schema evolution via Flask-Migrate / Alembic in the `migrations/` directory.

4. **Neon PostgreSQL:**
   - Provides a managed, serverless cloud PostgreSQL instance accessible over SSL/TLS.
   - Persists user credentials (hashed passwords) and personal notes independently of the stateless Render web container.

---

## 2. Source Code Management & Deployment Integration

- **Git & GitHub:** All source code, Dockerfiles, migrations, tests, and documentation are version-controlled in Git and hosted on GitHub.
- **Deployment Integration:** Render connects to the GitHub repository to build the Docker image (or Python service) and deploy updates automatically or manually upon branch pushes.
- **Secret Hygiene:** `.env` files and database backup dumps containing user data are excluded from Git via `.gitignore`. Only `.env.example` (containing non-secret placeholder keys) is committed.

---

## 3. Database Backup and Restoration Architecture

Because Neon PostgreSQL is a standard PostgreSQL database, logical backups and restorations are performed using official PostgreSQL client utilities:

- **Backup (`pg_dump`):** Extracts schema and data from the PostgreSQL database into a portable `.sql` or custom-format `.dump` file stored locally in `backups/` (git-ignored) or secure local storage during verification.
- **Restoration (`pg_restore` / `psql`):** Restores a previously captured dump into a target PostgreSQL instance (either a local Docker PostgreSQL container for recovery testing or a cloud PostgreSQL database) to verify data integrity and disaster recovery readiness.

---

## 4. Local Development vs. Cloud Deployment Infrastructure

To prevent environment drift while avoiding unnecessary cloud costs during early development, CloudNotes separates local and cloud infrastructure cleanly:

| Aspect | Local Development Infrastructure | Cloud Deployment Infrastructure |
|---|---|---|
| **Host Machine** | Local MacBook (macOS) with Antigravity IDE | Render Free Web Service (managed Linux container runtime) |
| **Application Runtime** | Python Flask via local `docker-compose.yml` (or local venv during unit dev) | Docker container built from `Dockerfile` running Flask + Gunicorn |
| **Database** | Local PostgreSQL container orchestrated by `docker-compose.yml` | Managed **Neon PostgreSQL** cloud database (Free Tier) |
| **Configuration** | Local `.env` file (git-ignored, modeled after `.env.example`) | Render Dashboard Environment Variables (`DATABASE_URL`, `SECRET_KEY`) |
| **Network & TLS** | `http://localhost:<port>` over local loopback / Docker bridge network | `https://<app>.onrender.com` with Render-managed TLS and SSL connection to Neon |
| **Backup Target** | Local `backups/` directory via `pg_dump` against local or remote DB | Logical `pg_dump` from Neon PostgreSQL connection string |

### Infrastructure Separation Principles

1. **No SQLite in Final Architecture:** Even in local development, Docker Compose provisions a PostgreSQL container so SQL dialects, constraints, and migrations match Neon PostgreSQL.
2. **Twelve-Factor Configuration:** The application code does not contain environment-specific hostnames or credentials; switching from local PostgreSQL to Neon PostgreSQL requires only changing `DATABASE_URL`.
3. **Stateless Web Tier:** No user notes or session state are stored on the container filesystem, ensuring Render container restarts or redeploys do not lose data.

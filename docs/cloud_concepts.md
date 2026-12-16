# Cloud Computing Concepts Mapping: CloudNotes

**Document Status:** Phase 1 — Conceptual & Implementation Mapping  
**Important Notice:** As of Phase 1, **none** of the cloud services or runtime implementations below have been deployed or executed. All concepts are currently **documented and scaffolded only**, with practical implementation scheduled across Phases 2–7.

---

## 1. Containerization through Docker

- **Cloud Concept:** OS-level virtualization / immutable application packaging so software runs consistently across development and production environments.
- **Practical Demonstration in CloudNotes:**
  - `Dockerfile` packages the Python runtime, system dependencies (such as PostgreSQL client libraries), `requirements.txt`, and the Flask application code into a single portable image.
  - `docker-compose.yml` orchestrates two local containers—the Flask web service and a PostgreSQL database—connected over an isolated Docker bridge network with a named volume for persistence.
- **Implementation Status:**
  - *Phase 1 (Current):* Placeholder `Dockerfile` and `docker-compose.yml` created; architecture documented.
  - *Phase 5 (Planned):* Full container build and local multi-container orchestration implemented and tested.

---

## 2. Cloud Application Hosting through Render

- **Cloud Concept:** Platform-as-a-Service (PaaS) hosting, automated build-and-deploy pipelines from Git, managed HTTPS termination, and stateless compute containers.
- **Practical Demonstration in CloudNotes:**
  - Source code hosted on GitHub is connected to **Render Free Web Service**.
  - Render builds the Dockerized Flask application and exposes it via a public `https://` endpoint without manual server provisioning or OS patching.
- **Implementation Status:**
  - *Phase 1 (Current):* Deployment architecture documented; no Render service created or deployed.
  - *Phase 6 (Planned):* GitHub integration and live Render Free Web Service deployment.

---

## 3. Cloud Database through Neon PostgreSQL

- **Cloud Concept:** Managed Database-as-a-Service (DBaaS) providing persistent, network-accessible relational storage decoupled from ephemeral web application containers.
- **Practical Demonstration in CloudNotes:**
  - **Neon PostgreSQL** (Free Tier) hosts the production `users` and `notes` tables.
  - SQLAlchemy connects to Neon over SSL using the `DATABASE_URL` environment variable, ensuring user notes survive Render container restarts or redeployments.
- **Implementation Status:**
  - *Phase 1 (Current):* Database architecture and `.env.example` placeholder documented; no Neon database provisioned.
  - *Phase 6 (Planned):* Neon project creation, schema migration, and live cloud connection.

---

## 4. Cloud Security (Authentication, Password Hashing, Environment Variables)

- **Cloud Concept:** Defense-in-depth for multi-tenant cloud web applications: identity verification, cryptographic credential protection, least-privilege data access, and externalized secret management.
- **Practical Demonstration in CloudNotes:**
  - **Authentication & Authorization:** Session-based login via `Flask-Login` with strict server-side ownership checks (`note.user_id == current_user.id`).
  - **Password Hashing:** Passwords hashed using strong cryptographic hashing (PBKDF2/bcrypt) before persistence; plaintext passwords never stored.
  - **Protected Environment Variables:** `SECRET_KEY` and `DATABASE_URL` stored in `.env` locally (excluded via `.gitignore`) and in Render's encrypted environment variable store in production.
  - **Transport Security:** HTTPS provided by Render and SSL-enforced PostgreSQL connections to Neon.
- **Implementation Status:**
  - *Phase 1 (Current):* `.gitignore` and `.env.example` created to enforce secret hygiene; security requirements documented.
  - *Phase 3 & 7 (Planned):* Authentication/hashing implemented in Phase 3; production security hardening audited in Phase 7.

---

## 5. Backup and Recovery through PostgreSQL Utilities

- **Cloud Concept:** Data durability, point-in-time/logical snapshotting, and verified disaster recovery procedures.
- **Practical Demonstration in CloudNotes:**
  - Logical backups captured from PostgreSQL using `pg_dump` and stored in `backups/` (excluded from Git).
  - Restoration verified using `pg_restore` or `psql` into a clean PostgreSQL target database, confirming schema and note records recover intact.
- **Implementation Status:**
  - *Phase 1 (Current):* `backups/` directory created and git-ignored; backup/recovery strategy documented.
  - *Phase 7 (Planned):* Live `pg_dump` execution and end-to-end restoration verification.

---

## Summary Matrix

| Cloud Concept | Actually Implemented in Phase 1 | Planned Implementation Phase |
|---|---|---|
| Containerization (Docker) | Directory & placeholder `Dockerfile` / `docker-compose.yml` only | Phase 5 |
| Cloud App Hosting (Render) | Architecture documentation only | Phase 6 |
| Cloud Database (Neon PostgreSQL) | Architecture & `.env.example` placeholder only | Phase 6 |
| Cloud Security (Auth, Hashing, Env Vars) | `.gitignore` & `.env.example` template only | Phase 3 & Phase 7 |
| Backup & Recovery (`pg_dump` / `pg_restore`) | `backups/` folder & `.gitignore` rules only | Phase 7 |

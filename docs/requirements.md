# Software Requirements Specification: CloudNotes

**Document Status:** Phase 1 — Requirements Baseline

---

## 1. User Roles

- **Guest (Unauthenticated User):** Can access the landing/login/registration pages only. Cannot view, create, edit, search, or delete notes.
- **Registered User (Authenticated User):** Can log in, log out, and perform full CRUD and search operations on their own personal notes.

---

## 2. Functional Requirements

| ID | Requirement | Description | Planned Phase |
|---|---|---|---|
| **FR-1** | User Registration | Users can create an account with a unique username/email and a password meeting minimum length/complexity rules. | Phase 3 |
| **FR-2** | User Login | Registered users can authenticate with their credentials to start a secure session. | Phase 3 |
| **FR-3** | User Logout | Authenticated users can terminate their session and be redirected to the login/landing page. | Phase 3 |
| **FR-4** | Route Protection & Ownership | Unauthenticated requests to note routes redirect to login; users can only access or modify notes where `note.user_id == current_user.id`. | Phase 3 & 4 |
| **FR-5** | Create Note | Authenticated users can create a new note with a required title and body content, automatically timestamped. | Phase 4 |
| **FR-6** | View Notes List | Authenticated users can view a dashboard listing all their notes, ordered by most recently updated or created. | Phase 4 |
| **FR-7** | View Single Note | Authenticated users can open and read the full content and timestamps of any of their own notes. | Phase 4 |
| **FR-8** | Edit Note | Authenticated users can modify the title and content of an existing note they own, updating the `updated_at` timestamp. | Phase 4 |
| **FR-9** | Delete Note | Authenticated users can delete an existing note they own with confirmation to prevent accidental loss. | Phase 4 |
| **FR-10** | Search Notes | Authenticated users can search their own notes by keyword matching against note title and content. | Phase 4 |

---

## 3. Non-Functional Requirements

| ID | Category | Requirement | Planned Phase |
|---|---|---|---|
| **NFR-1** | Security | Passwords must be hashed (e.g., PBKDF2/bcrypt via Werkzeug/Flask-Bcrypt) before storage. Plaintext passwords must never be stored or logged. | Phase 3 |
| **NFR-2** | Secret Management | `SECRET_KEY` and `DATABASE_URL` must be loaded from environment variables; `.env` must remain excluded from Git. | Phase 2 & 7 |
| **NFR-3** | Database Integrity | PostgreSQL must be used for both local containerized testing and cloud production; foreign keys must enforce user-note ownership. | Phase 2, 5, 6 |
| **NFR-4** | Portability | The application must build and run identically inside a Docker container on macOS (local) and Linux (Render). | Phase 5 & 6 |
| **NFR-5** | Usability | UI must use Bootstrap 5 for responsive layout, clear navigation, and user-friendly flash feedback messages. | Phase 2 & 4 |
| **NFR-6** | Backup & Recovery | Database backups must be reproducible via `pg_dump` and verifiable via restoration into PostgreSQL. | Phase 7 |
| **NFR-7** | Cost Constraint | All hosting, database, and tooling components must operate strictly on free tiers. | All Phases |

---

## 4. Technical Constraints

- **Approved Stack Only:** Python Flask, SQLAlchemy, PostgreSQL, HTML5/CSS3/Bootstrap 5, Docker, Docker Compose, Git/GitHub, Render Free Web Service, Neon PostgreSQL.
- **Excluded Technologies:** No React, no AI/ML, no Kubernetes, no microservices, no AWS/Azure paid services, no SQLite as final database.
- **Platform:** Developed on macOS (MacBook) using Antigravity IDE; deployed to Render Linux container environment.

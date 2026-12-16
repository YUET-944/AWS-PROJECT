# Testing Strategy: CloudNotes

**Document Status:** Phase 1 — Testing Plan (No tests have been written or executed in Phase 1.)

---

## 1. Testing Objectives

The testing strategy ensures that CloudNotes functions reliably, enforces user-level security and data isolation, runs reproducibly inside Docker containers, and recovers cleanly from database backups.

---

## 2. Testing Levels & Scope

| Level | Scope | Tools | Planned Phase |
|---|---|---|---|
| **Unit Testing** | Password hashing, `User` and `Note` model validation, configuration loading | `pytest` | Phase 2–3 |
| **Integration Testing** | Flask routes, registration/login flows, session protection, CRUD + search queries against PostgreSQL | `pytest`, Flask test client | Phase 3–4 |
| **Container & Local Stack Testing** | Building `Dockerfile`, running `docker compose up`, verifying Flask ↔ local PostgreSQL connectivity and migrations | Docker, Docker Compose | Phase 5 |
| **Cloud Deployment Verification** | Verifying live Render HTTPS URL, Neon PostgreSQL persistence across restarts, and environment variable isolation | Browser, `curl` / HTTP checks | Phase 6 |
| **Backup & Recovery Testing** | Running `pg_dump` against PostgreSQL and restoring via `pg_restore`/`psql` to verify zero data loss | `pg_dump`, `pg_restore`, `psql` | Phase 7 |

---

## 3. Key Test Scenarios (Planned)

1. **Authentication & Access Control:**
   - Unauthenticated access to `/notes` redirects to login.
   - Registration rejects duplicate usernames/emails and stores only hashed passwords.
   - Login succeeds with valid credentials and fails gracefully with invalid credentials.
2. **Data Isolation (Multi-User Security):**
   - User A cannot view, edit, or delete User B's notes (returns 403 Forbidden or 404 Not Found).
3. **Notes CRUD & Search:**
   - Creating a note persists title, content, timestamps, and `user_id` in PostgreSQL.
   - Editing updates content and `updated_at`.
   - Deleting removes the record from PostgreSQL.
   - Search returns only matching notes belonging to the logged-in user.
4. **Backup & Restore Integrity:**
   - Restoring a `pg_dump` archive into a fresh PostgreSQL database reproduces all user accounts and notes accurately.

---

## 4. Phase 1 Verification Statement

In Phase 1, no application code exists; therefore, **no automated or cloud tests have been run**. Phase 1 verification is limited to inspecting the directory tree, verifying all required placeholder and documentation files exist, and confirming consistency across all documents.

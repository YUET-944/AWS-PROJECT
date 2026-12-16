# Submission Checklist: CloudNotes

**Course:** Cloud Computing  
**Project:** CloudNotes — Cloud-Based Notes Management System  
**Submission Deadline:** 16 December 2026  
**Total Marks:** 20

---

## Phase 1: Project Foundation & Documentation (Current)
- [x] Workspace inspected before creating files
- [x] `CloudNotes/` folder structure created (`app/`, `app/templates/`, `app/static/`, `app/static/css/`, `docs/`, `tests/`, `backups/`, `migrations/`)
- [x] Placeholder files created (`config.py`, `run.py`, `requirements.txt`, `Dockerfile`, `docker-compose.yml`, `.env.example`, `.gitignore`)
- [x] `README.md` created with overview, stack, architecture, setup overview, and documentation index
- [x] All 7 formal documents created in `docs/` (`project_proposal.md`, `system_architecture.md`, `requirements.md`, `development_roadmap.md`, `cloud_concepts.md`, `testing_strategy.md`, `submission_checklist.md`)
- [x] No application logic, dependencies, or fabricated cloud/test claims introduced

## Phase 2: Backend Development (Pending)
- [ ] Flask application factory and `config.py` environment classes implemented
- [ ] SQLAlchemy `User` and `Note` models defined
- [ ] Initial database migrations generated in `migrations/`
- [ ] Base Bootstrap 5 template created in `app/templates/`

## Phase 3: Authentication System (Pending)
- [ ] User registration, login, and logout routes implemented
- [ ] Password hashing verified (no plaintext passwords)
- [ ] Protected routes enforce authenticated sessions

## Phase 4: Notes Management (Pending)
- [ ] Create, view, edit, delete, and search notes implemented
- [ ] Strict user ownership checks enforced on all note operations

## Phase 5: Docker & Local Testing (Pending)
- [ ] `Dockerfile` and `docker-compose.yml` implemented and tested locally
- [ ] Automated tests in `tests/` passing against PostgreSQL

## Phase 6: Cloud Infrastructure & Deployment (Pending)
- [ ] Code pushed to GitHub repository
- [ ] Neon PostgreSQL database provisioned and migrated
- [ ] Render Free Web Service deployed and connected to Neon via environment variables

## Phase 7: Cloud Security, Backup & Recovery (Pending)
- [ ] Production security settings verified (`DEBUG=False`, env vars, SSL)
- [ ] `pg_dump` backup captured and restoration verified

## Phase 8: Final Submission & Demonstration (Pending)
- [ ] End-to-end live demonstration rehearsed and verified
- [ ] Final repository and documentation package submitted before 16 December 2026

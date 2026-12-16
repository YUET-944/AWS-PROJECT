# Project Proposal: CloudNotes — Cloud-Based Notes Management System

**Course:** Cloud Computing  
**Project Name:** CloudNotes  
**Full Title:** Cloud-Based Notes Management System  
**Submission Deadline:** 16 December 2026  
**Project Marks:** 20  
**Development Environment:** Local macOS (MacBook) using Antigravity IDE  
**Document Status:** Phase 1 — Project Foundation & Documentation (No application logic or cloud deployment implemented yet)

---

## 1. Introduction

Modern academic and professional workflows rely heavily on digital note-taking for capturing lecture summaries, project specifications, research references, and daily tasks. Traditional local note-taking tools store data on a single device, limiting accessibility, risking data loss upon hardware failure, and complicating synchronization across environments.

**CloudNotes** is a cloud-based web application designed to allow registered users to create, view, edit, delete, search, and securely manage their personal notes from any internet-connected device. Built using Python Flask, SQLAlchemy, Bootstrap 5, Docker, and PostgreSQL, the system demonstrates core cloud computing principles including containerization, Platform-as-a-Service (PaaS) web hosting, managed cloud database persistence, environment-based security, and database backup and recovery.

---

## 2. Problem Statement

Users who rely on local-only text files or desktop note applications face several recurring challenges:

1. **Lack of Ubiquitous Access:** Notes stored locally on a single machine cannot be accessed remotely when switching devices or working across different locations.
2. **Data Loss Risk:** Without centralized persistence and structured backup procedures, accidental deletion, disk corruption, or device loss results in permanent loss of critical information.
3. **Inconsistent Environments:** Deploying web applications across different machines often fails due to mismatched operating system libraries, Python versions, and database configurations.
4. **Security Gaps:** Unauthenticated or plaintext storage exposes personal notes to unauthorized access.

There is a need for a lightweight, secure, containerized, and cloud-hosted notes management system that addresses these issues using industry-standard open-source tools and free-tier cloud infrastructure.

---

## 3. Proposed Solution

CloudNotes addresses these challenges through a three-tier web architecture packaged in a reproducible Docker container and deployed to managed cloud services:

- **Presentation Layer:** A responsive web interface built with HTML5, CSS3, and Bootstrap 5, rendered server-side by Flask templates.
- **Application Layer:** A Python Flask backend using SQLAlchemy ORM to handle user authentication, session management, input validation, and CRUD (Create, Read, Update, Delete) plus search operations for notes.
- **Data Layer:** A PostgreSQL relational database—run locally inside Docker Compose during development and hosted on **Neon PostgreSQL** in the cloud—persisting user accounts and notes.
- **Containerization & Deployment:** Docker packages the Flask application and its dependencies into a portable image. Source code is managed via Git and GitHub, integrated with **Render Free Web Service** for cloud hosting.

---

## 4. Project Objectives

1. Design and document a clean, modular cloud-native web application architecture prior to implementation.
2. Implement secure user registration, login, logout, and password hashing so each user can access only their own notes.
3. Provide complete note management capabilities: create, view, edit, delete, and keyword search.
4. Containerize the Flask application using Docker and orchestrate local development with Docker Compose and a local PostgreSQL instance.
5. Deploy the application to Render Free Web Service connected to a managed Neon PostgreSQL database using protected environment variables.
6. Establish and verify PostgreSQL backup and restoration workflows using standard PostgreSQL utilities (`pg_dump` and `pg_restore` / `psql`).
7. Deliver comprehensive technical documentation, automated tests, and a reproducible demonstration for final evaluation.

---

## 5. Project Scope

### In Scope
- User account registration, authentication, and session-based access control.
- Personal notes CRUD operations (create, read/view, update/edit, delete) and search filtering.
- Responsive Bootstrap 5 user interface.
- PostgreSQL database schema managed via SQLAlchemy and migrations.
- Docker and Docker Compose configuration for local development and testing.
- Cloud deployment on Render Free Web Service with Neon PostgreSQL.
- Database backup and restoration procedures using PostgreSQL CLI utilities.
- Formal project documentation and automated test suite.

### Out of Scope
- Paid cloud services (AWS, Azure, or paid Render/Neon tiers).
- Frontend JavaScript frameworks (e.g., React, Angular, Vue).
- Artificial intelligence, machine learning, or natural language processing features.
- Microservices architecture or Kubernetes orchestration.
- Real-time collaborative editing, file attachments, or mobile native applications.
- SQLite as the final production database.

---

## 6. Functional Requirements

- **FR-1 User Registration:** New users must be able to register with a unique username/email and password.
- **FR-2 User Authentication:** Registered users must be able to log in and log out securely.
- **FR-3 Access Isolation:** Authenticated users must only be able to view, edit, search, and delete their own notes.
- **FR-4 Create Note:** Authenticated users must be able to create a note with a title and body content.
- **FR-5 View Notes:** Authenticated users must be able to view a list of their notes and inspect individual note details.
- **FR-6 Edit Note:** Authenticated users must be able to update the title and content of existing notes.
- **FR-7 Delete Note:** Authenticated users must be able to delete their own notes.
- **FR-8 Search Notes:** Authenticated users must be able to search their notes by keyword across titles and content.

*(Detailed acceptance criteria are documented in `docs/requirements.md`.)*

---

## 7. Non-Functional Requirements

- **NFR-1 Security:** Passwords must be hashed using a strong cryptographic hashing algorithm; sensitive configuration (database URLs, secret keys) must be injected via environment variables and never hardcoded.
- **NFR-2 Portability:** The application must run consistently across local macOS development and cloud Linux environments via Docker.
- **NFR-3 Usability:** The web interface must be clean, intuitive, and responsive across desktop and mobile viewports using Bootstrap 5.
- **NFR-4 Reliability & Recoverability:** Data must persist in PostgreSQL with documented and tested backup (`pg_dump`) and restore (`pg_restore`/`psql`) procedures.
- **NFR-5 Maintainability:** Code must follow a modular Flask structure with clear separation of configuration, models, routes, templates, and tests.
- **NFR-6 Cost Efficiency:** All selected tools and cloud services must operate within free tiers without requiring paid subscriptions.

---

## 8. Proposed Technologies

| Layer / Concern | Approved Technology |
|---|---|
| Frontend | HTML5, CSS3, Bootstrap 5 |
| Backend | Python Flask |
| ORM | SQLAlchemy |
| Database | PostgreSQL (Local Docker & Neon Cloud) |
| Containerization | Docker |
| Local Orchestration | Docker Compose |
| Cloud Application Hosting | Render Free Web Service |
| Cloud Database | Neon PostgreSQL |
| Version Control & CI/CD Trigger | Git and GitHub |

---

## 9. Cloud Computing Concepts

CloudNotes practically demonstrates five foundational cloud computing concepts:
1. **Containerization (Docker):** Packaging application code, runtime, and dependencies into an immutable, portable container image.
2. **Platform-as-a-Service Hosting (Render):** Deploying and serving a containerized web application over HTTPS without managing underlying virtual machines.
3. **Database-as-a-Service (Neon PostgreSQL):** Offloading database provisioning, storage, and availability to a managed cloud PostgreSQL provider.
4. **Cloud Security:** Protecting user data via authentication, password hashing, session management, and environment-variable secret injection.
5. **Backup and Disaster Recovery:** Executing logical database backups and verifying restoration using PostgreSQL utilities.

*(Detailed mapping and phase-wise implementation status are provided in `docs/cloud_concepts.md`.)*

---

## 10. Expected Outcomes

Upon completion of all eight project phases, CloudNotes will be a publicly accessible, containerized Flask web application backed by a managed Neon PostgreSQL database. Users will be able to register, authenticate, and manage personal notes securely from any browser, while the project repository will demonstrate clean software architecture, automated testing, and verified database backup/restore operations.

---

## 11. Deliverables

1. **Phase 1:** Project directory structure, placeholder configuration files, and formal documentation suite (`docs/` and `README.md`).
2. **Phases 2–4:** Complete Flask backend, SQLAlchemy models, authentication system, and notes management UI.
3. **Phase 5:** Working `Dockerfile`, `docker-compose.yml`, and passing local test suite.
4. **Phases 6–7:** Live Render deployment connected to Neon PostgreSQL, hardened security configuration, and verified backup/restore artifacts.
5. **Phase 8:** Final submission package, live demonstration, and completed verification checklist.

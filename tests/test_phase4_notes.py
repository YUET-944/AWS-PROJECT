"""
CloudNotes — Phase 4 Notes Management Tests

Tests note creation, viewing, editing, deletion, keyword search,
unauthenticated protection, and strict per-user ownership isolation
against PostgreSQL (cloudnotes_test).
"""

from dotenv import load_dotenv
import pytest

from app import create_app, db
from app.models import Note, User

load_dotenv()


@pytest.fixture()
def client():
    """Create a fresh test database schema and Flask test client per test."""
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app.test_client()
        db.session.remove()
        db.drop_all()


def _create_and_login_user(
    client, username="alice", email="alice@example.com", password="password123"
):
    """Register and log in a user via test client."""
    client.post(
        "/auth/register",
        data={
            "username": username,
            "email": email,
            "password": password,
            "confirm_password": password,
        },
        follow_redirects=False,
    )
    client.post(
        "/auth/login",
        data={"email": email, "password": password},
        follow_redirects=False,
    )
    return User.query.filter_by(email=email).first()


def test_create_and_view_note(client):
    """Verify authenticated user can create a note and view it on dashboard and detail page."""
    user = _create_and_login_user(client)

    res_create = client.post(
        "/notes/create",
        data={"title": "Lecture 1", "content": "Cloud computing models: IaaS, PaaS, SaaS."},
        follow_redirects=True,
    )
    assert res_create.status_code == 200
    assert b"Note created successfully." in res_create.data
    assert b"Lecture 1" in res_create.data

    note = Note.query.filter_by(user_id=user.id, title="Lecture 1").first()
    assert note is not None

    res_view = client.get(f"/notes/{note.id}")
    assert res_view.status_code == 200
    assert b"Lecture 1" in res_view.data
    assert b"Cloud computing models: IaaS, PaaS, SaaS." in res_view.data
    assert b"Created:" in res_view.data
    assert b"Last Updated:" in res_view.data


def test_edit_note(client):
    """Verify authenticated user can edit their own note."""
    user = _create_and_login_user(client)
    note = Note(title="Old Title", content="Old body", user_id=user.id)
    db.session.add(note)
    db.session.commit()

    res_edit = client.post(
        f"/notes/{note.id}/edit",
        data={"title": "Updated Title", "content": "Updated body content"},
        follow_redirects=True,
    )
    assert res_edit.status_code == 200
    assert b"Note updated successfully." in res_edit.data
    assert b"Updated Title" in res_edit.data
    assert b"Updated body content" in res_edit.data

    refreshed = db.session.get(Note, note.id)
    assert refreshed.title == "Updated Title"
    assert refreshed.content == "Updated body content"


def test_delete_note(client):
    """Verify authenticated user can delete their own note."""
    user = _create_and_login_user(client)
    note = Note(title="Temp Note", content="Delete me", user_id=user.id)
    db.session.add(note)
    db.session.commit()
    note_id = note.id

    res_del = client.post(f"/notes/{note_id}/delete", follow_redirects=True)
    assert res_del.status_code == 200
    assert b"Note deleted successfully." in res_del.data
    assert db.session.get(Note, note_id) is None


def test_search_notes_by_title_and_content(client):
    """Verify search filters personal notes by title or content."""
    alice = _create_and_login_user(client, username="alice", email="alice@example.com")
    bob = User(username="bob", email="bob@example.com")
    bob.set_password("password123")
    db.session.add(bob)
    db.session.flush()

    db.session.add_all(
        [
            Note(title="Docker Guide", content="Container basics", user_id=alice.id),
            Note(title="Exam Prep", content="Review PostgreSQL backups", user_id=alice.id),
            Note(title="Bob Secret", content="Docker secret from Bob", user_id=bob.id),
        ]
    )
    db.session.commit()

    res_title = client.get("/dashboard?q=Docker")
    assert res_title.status_code == 200
    assert b"Docker Guide" in res_title.data
    assert b"Exam Prep" not in res_title.data
    assert b"Bob Secret" not in res_title.data

    res_content = client.get("/dashboard?q=PostgreSQL")
    assert res_content.status_code == 200
    assert b"Exam Prep" in res_content.data
    assert b"Docker Guide" not in res_content.data


def test_unauthenticated_notes_access_blocked(client):
    """Verify unauthenticated users are redirected to login for all note routes."""
    for path in ["/notes/create", "/notes/1", "/notes/1/edit"]:
        res = client.get(path, follow_redirects=False)
        assert res.status_code == 302
        assert "/auth/login" in res.headers["Location"]

    res_del = client.post("/notes/1/delete", follow_redirects=False)
    assert res_del.status_code == 302
    assert "/auth/login" in res_del.headers["Location"]


def test_cannot_access_another_users_note(client):
    """Verify User B cannot view, edit, or delete User A's note (403 Forbidden)."""
    alice = User(username="alice", email="alice@example.com")
    alice.set_password("password123")
    db.session.add(alice)
    db.session.flush()

    alice_note = Note(
        title="Alice Private Note",
        content="Confidential content",
        user_id=alice.id,
    )
    db.session.add(alice_note)
    db.session.commit()
    note_id = alice_note.id

    _create_and_login_user(client, username="bob", email="bob@example.com")

    assert client.get(f"/notes/{note_id}").status_code == 403
    assert client.get(f"/notes/{note_id}/edit").status_code == 403
    assert (
        client.post(
            f"/notes/{note_id}/edit",
            data={"title": "Hacked", "content": "Hacked"},
        ).status_code
        == 403
    )
    assert client.post(f"/notes/{note_id}/delete").status_code == 403

    unchanged = db.session.get(Note, note_id)
    assert unchanged is not None
    assert unchanged.title == "Alice Private Note"

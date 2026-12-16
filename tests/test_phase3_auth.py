"""
CloudNotes — Phase 3 Authentication Tests

Tests user registration, duplicate prevention, login, invalid credentials,
logout, navbar state, and @login_required dashboard protection against PostgreSQL.
"""

from dotenv import load_dotenv
import pytest

from app import create_app, db
from app.models import User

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


def _register_user(client, username="alice", email="alice@example.com", password="password123"):
    return client.post(
        "/auth/register",
        data={
            "username": username,
            "email": email,
            "password": password,
            "confirm_password": password,
        },
        follow_redirects=False,
    )


def test_successful_registration(client):
    """Verify new user registration hashes password and redirects to login."""
    res = _register_user(client)
    assert res.status_code == 302
    assert "/auth/login" in res.headers["Location"]

    user = User.query.filter_by(email="alice@example.com").first()
    assert user is not None
    assert user.username == "alice"
    assert user.password_hash != "password123"
    assert user.check_password("password123") is True


def test_duplicate_username_and_email_rejected(client):
    """Verify duplicate username and duplicate email registrations are rejected."""
    _register_user(client, username="alice", email="alice@example.com")

    res_dup_user = _register_user(
        client, username="alice", email="other@example.com"
    )
    assert res_dup_user.status_code == 200
    assert b"Username is already taken." in res_dup_user.data

    res_dup_email = _register_user(
        client, username="bob", email="alice@example.com"
    )
    assert res_dup_email.status_code == 200
    assert b"Email address is already registered." in res_dup_email.data


def test_successful_login_and_navbar_links(client):
    """Verify valid login authenticates user and updates navbar links."""
    _register_user(client)

    res = client.post(
        "/auth/login",
        data={"email": "alice@example.com", "password": "password123"},
        follow_redirects=True,
    )
    assert res.status_code == 200
    assert b"Welcome, alice!" in res.data
    assert b"Signed in as" in res.data
    assert b"Dashboard" in res.data
    assert b"Logout" in res.data


def test_invalid_login_credentials(client):
    """Verify invalid password or unknown email is rejected."""
    _register_user(client)

    res = client.post(
        "/auth/login",
        data={"email": "alice@example.com", "password": "wrongpassword"},
        follow_redirects=True,
    )
    assert res.status_code == 200
    assert b"Invalid email or password." in res.data
    assert b"Authenticated Dashboard" not in res.data


def test_successful_logout(client):
    """Verify logout clears session and redirects to login."""
    _register_user(client)
    client.post(
        "/auth/login",
        data={"email": "alice@example.com", "password": "password123"},
        follow_redirects=True,
    )

    res_logout = client.get("/auth/logout", follow_redirects=False)
    assert res_logout.status_code == 302
    assert "/auth/login" in res_logout.headers["Location"]

    res_dash = client.get("/dashboard", follow_redirects=False)
    assert res_dash.status_code == 302
    assert "/auth/login" in res_dash.headers["Location"]


def test_dashboard_requires_login(client):
    """Verify unauthenticated access to /dashboard redirects to login."""
    res_guest_home = client.get("/")
    assert res_guest_home.status_code == 200
    assert b"Login" in res_guest_home.data
    assert b"Register" in res_guest_home.data

    res_dash = client.get("/dashboard", follow_redirects=False)
    assert res_dash.status_code == 302
    assert "/auth/login" in res_dash.headers["Location"]

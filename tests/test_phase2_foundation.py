"""
CloudNotes — Phase 2 Foundation Tests

Verifies configuration classes, application factory initialization,
SQLAlchemy model definitions/relationships, password hashing, and base routes.
"""

import pytest

from app import create_app, db, login_manager, migrate
from app.models import Note, User
from config import DevelopmentConfig, ProductionConfig, TestingConfig


def test_config_classes_and_defaults():
    """Verify environment configuration classes and SQLAlchemy defaults."""
    assert DevelopmentConfig.DEBUG is True
    assert DevelopmentConfig.SQLALCHEMY_TRACK_MODIFICATIONS is False
    assert "postgresql://" in DevelopmentConfig.SQLALCHEMY_DATABASE_URI

    assert TestingConfig.TESTING is True
    assert TestingConfig.DEBUG is False
    assert TestingConfig.SQLALCHEMY_TRACK_MODIFICATIONS is False
    assert "postgresql://" in TestingConfig.SQLALCHEMY_DATABASE_URI


def test_production_config_fails_safely_without_secrets(monkeypatch):
    """Verify ProductionConfig raises RuntimeError when secrets are missing."""
    monkeypatch.delenv("SECRET_KEY", raising=False)
    monkeypatch.delenv("DATABASE_URL", raising=False)

    with pytest.raises(RuntimeError, match="SECRET_KEY"):
        create_app("production")


def test_production_config_normalizes_postgres_scheme(monkeypatch):
    """Verify ProductionConfig accepts env secrets and normalizes postgres://."""
    monkeypatch.setenv("SECRET_KEY", "unit-test-secret-key")
    monkeypatch.setenv("DATABASE_URL", "postgres://user:pass@localhost:5432/db")

    app = create_app("production")
    assert app.config["DEBUG"] is False
    assert app.config["SQLALCHEMY_DATABASE_URI"] == (
        "postgresql://user:pass@localhost:5432/db"
    )


def test_app_factory_initializes_extensions():
    """Verify Flask app factory initializes SQLAlchemy, Migrate, and LoginManager."""
    app = create_app("testing")
    assert app is not None
    assert "sqlalchemy" in app.extensions
    assert migrate is not None
    assert login_manager.login_view == "auth.login"


def test_user_and_note_models_and_relationships():
    """Verify User and Note columns, relationships, and password hashing."""
    user = User(username="alice", email="alice@example.com")
    user.set_password("StrongPass123!")

    assert user.password_hash != "StrongPass123!"
    assert user.check_password("StrongPass123!") is True
    assert user.check_password("WrongPass") is False

    # Verify table names and relationship metadata
    assert User.__tablename__ == "users"
    assert Note.__tablename__ == "notes"
    assert "user_id" in Note.__table__.columns
    fk = list(Note.__table__.columns["user_id"].foreign_keys)[0]
    assert fk.column.table.name == "users"
    assert fk.ondelete == "CASCADE"


def test_base_routes_and_error_handler():
    """Verify index, health, and 404 routes respond as expected."""
    app = create_app("testing")
    client = app.test_client()

    res_index = client.get("/")
    assert res_index.status_code == 200
    assert b"CloudNotes" in res_index.data

    res_health = client.get("/health")
    assert res_health.status_code == 200
    assert res_health.get_json() == {"status": "ok", "service": "cloudnotes"}

    res_404 = client.get("/does-not-exist")
    assert res_404.status_code == 404

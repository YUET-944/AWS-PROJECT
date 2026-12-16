"""
CloudNotes — Application Configuration

Defines environment-specific configuration classes (DevelopmentConfig,
TestingConfig, ProductionConfig) reading sensitive settings from environment
variables.
"""

import os


def _normalize_database_url(url: str | None) -> str | None:
    """Normalize legacy postgres:// URLs to postgresql:// for SQLAlchemy 2.x."""
    if url and url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql://", 1)
    return url


class BaseConfig:
    """Shared baseline configuration across all environments."""

    SECRET_KEY = os.environ.get("SECRET_KEY")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
    }
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    REMEMBER_COOKIE_HTTPONLY = True

    @classmethod
    def validate(cls) -> None:
        """Hook for environment-specific configuration validation."""
        return None


class DevelopmentConfig(BaseConfig):
    """Local development configuration."""

    DEBUG = True
    SECRET_KEY = os.environ.get("SECRET_KEY") or "dev-only-change-before-production"
    SQLALCHEMY_DATABASE_URI = _normalize_database_url(
        os.environ.get("DATABASE_URL")
        or "postgresql://localhost:5432/cloudnotes_db"
    )


class TestingConfig(BaseConfig):
    """Automated testing configuration."""

    TESTING = True
    DEBUG = False
    SECRET_KEY = os.environ.get("SECRET_KEY") or "test-only-secret-key"
    SQLALCHEMY_DATABASE_URI = _normalize_database_url(
        os.environ.get("TEST_DATABASE_URL")
        or os.environ.get("DATABASE_URL")
        or "postgresql://localhost:5432/cloudnotes_test"
    )
    WTF_CSRF_ENABLED = False


class ProductionConfig(BaseConfig):
    """Production configuration for cloud deployment (Render + Neon PostgreSQL)."""

    DEBUG = False
    TESTING = False
    SESSION_COOKIE_SECURE = True
    REMEMBER_COOKIE_SECURE = True
    SECRET_KEY = os.environ.get("SECRET_KEY")
    SQLALCHEMY_DATABASE_URI = _normalize_database_url(
        os.environ.get("DATABASE_URL")
    )

    @classmethod
    def validate(cls) -> None:
        """Fail safely if essential production secrets are missing."""
        cls.SECRET_KEY = os.environ.get("SECRET_KEY")
        cls.SQLALCHEMY_DATABASE_URI = _normalize_database_url(
            os.environ.get("DATABASE_URL")
        )
        missing = []
        if not cls.SECRET_KEY:
            missing.append("SECRET_KEY")
        if not cls.SQLALCHEMY_DATABASE_URI:
            missing.append("DATABASE_URL")
        if missing:
            raise RuntimeError(
                f"ProductionConfig requires missing environment variable(s): "
                f"{', '.join(missing)}"
            )


config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}

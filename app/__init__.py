"""
CloudNotes — Flask Application Factory

Initializes the Flask application, configuration, SQLAlchemy, Flask-Migrate,
Flask-Login, error handlers, and blueprint registration hooks.
"""

import os
from flask import Flask, jsonify, render_template, request
from flask_login import LoginManager, current_user, login_required
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

from config import config_by_name

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message_category = "warning"


def create_app(config_name: str | None = None) -> Flask:
    """Create and configure the Flask application instance."""
    resolved_name = (
        config_name or os.environ.get("FLASK_CONFIG", "development")
    ).lower()

    if resolved_name not in config_by_name:
        raise ValueError(
            f"Unknown configuration name '{resolved_name}'. "
            f"Expected one of: {', '.join(config_by_name.keys())}"
        )

    config_class = config_by_name[resolved_name]
    config_class.validate()

    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # Import models so SQLAlchemy and Flask-Migrate register metadata
    from app.models import Note, User  # noqa: F401

    @login_manager.user_loader
    def load_user(user_id: str) -> User | None:
        """Load a user by ID for Flask-Login session management."""
        try:
            return db.session.get(User, int(user_id))
        except (TypeError, ValueError):
            return None

    _register_blueprints(app)
    _register_error_handlers(app)

    @app.route("/")
    def index():
        """Landing page."""
        return render_template("base.html")

    @app.route("/dashboard")
    @login_required
    def dashboard():
        """Protected user notes dashboard with keyword search."""
        search_query = (request.args.get("q") or "").strip()
        query = Note.query.filter_by(user_id=current_user.id)
        if search_query:
            pattern = f"%{search_query}%"
            query = query.filter(
                db.or_(Note.title.ilike(pattern), Note.content.ilike(pattern))
            )
        notes = query.order_by(Note.updated_at.desc()).all()
        return render_template(
            "base.html",
            dashboard_view=True,
            notes=notes,
            search_query=search_query,
        )

    @app.route("/health")
    def health():
        """Lightweight health check endpoint."""
        return jsonify({"status": "ok", "service": "cloudnotes"}), 200

    return app


def _register_blueprints(app: Flask) -> None:
    """
    Register application blueprints.

    Phase 3 registers the authentication blueprint (auth_bp).
    Phase 4 registers the notes management blueprint (notes_bp).
    """
    from app.auth import auth_bp
    from app.notes import notes_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(notes_bp)


def _register_error_handlers(app: Flask) -> None:
    """Register baseline HTTP error handlers."""

    @app.errorhandler(403)
    def forbidden_error(error):
        return (
            "<h1>403 — Forbidden</h1>"
            "<p>You do not have permission to access this resource.</p>",
            403,
        )

    @app.errorhandler(404)
    def not_found_error(error):
        return (
            "<h1>404 — Page Not Found</h1>"
            "<p>The requested resource could not be found.</p>",
            404,
        )

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return (
            "<h1>500 — Internal Server Error</h1>"
            "<p>An unexpected error occurred. Please try again later.</p>",
            500,
        )

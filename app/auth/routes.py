"""
CloudNotes — Authentication Routes

Handles user registration, login, and logout using Flask-Login and the User model.
"""

from flask import flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from app import db
from app.auth import auth_bp
from app.models import User


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Register a new user account."""
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        username = (request.form.get("username") or "").strip()
        email = (request.form.get("email") or "").strip().lower()
        password = request.form.get("password") or ""
        confirm_password = request.form.get("confirm_password") or ""

        if not username or not email or not password or not confirm_password:
            flash("All fields are required.", "danger")
            return render_template(
                "auth/register.html", username=username, email=email
            )

        if len(password) < 6:
            flash("Password must be at least 6 characters long.", "danger")
            return render_template(
                "auth/register.html", username=username, email=email
            )

        if password != confirm_password:
            flash("Passwords do not match.", "danger")
            return render_template(
                "auth/register.html", username=username, email=email
            )

        if User.query.filter_by(username=username).first():
            flash("Username is already taken.", "danger")
            return render_template(
                "auth/register.html", username=username, email=email
            )

        if User.query.filter_by(email=email).first():
            flash("Email address is already registered.", "danger")
            return render_template(
                "auth/register.html", username=username, email=email
            )

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        flash("Registration successful. Please log in.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Authenticate an existing user and start a session."""
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        email = (request.form.get("email") or "").strip().lower()
        password = request.form.get("password") or ""

        if not email or not password:
            flash("Email and password are required.", "danger")
            return render_template("auth/login.html", email=email)

        user = User.query.filter_by(email=email).first()
        if user is None or not user.check_password(password):
            flash("Invalid email or password.", "danger")
            return render_template("auth/login.html", email=email)

        login_user(user)
        flash(f"Welcome back, {user.username}!", "success")

        next_page = request.args.get("next")
        if next_page and next_page.startswith("/") and not next_page.startswith("//"):
            return redirect(next_page)
        return redirect(url_for("dashboard"))

    return render_template("auth/login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    """Log out the current user and clear their session."""
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("auth.login"))

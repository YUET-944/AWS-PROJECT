"""
CloudNotes — Notes Management Routes

Implements create, view, edit, and delete operations for personal notes,
enforcing authentication and strict per-user ownership.
"""

from flask import abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from app import db
from app.models import Note
from app.notes import notes_bp


def _get_owned_note(note_id: int) -> Note:
    """Fetch a note by ID and ensure it belongs to the current user."""
    note = db.session.get(Note, note_id)
    if note is None:
        abort(404)
    if note.user_id != current_user.id:
        abort(403)
    return note


@notes_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_note():
    """Create a new personal note for the logged-in user."""
    if request.method == "POST":
        title = (request.form.get("title") or "").strip()
        content = (request.form.get("content") or "").strip()

        if not title or not content:
            flash("Both title and content are required.", "danger")
            return render_template(
                "notes/create.html", title=title, content=content
            )

        if len(title) > 200:
            flash("Title cannot exceed 200 characters.", "danger")
            return render_template(
                "notes/create.html", title=title, content=content
            )

        note = Note(title=title, content=content, user_id=current_user.id)
        db.session.add(note)
        db.session.commit()

        flash("Note created successfully.", "success")
        return redirect(url_for("dashboard"))

    return render_template("notes/create.html")


@notes_bp.route("/<int:note_id>")
@login_required
def view_note(note_id: int):
    """Display a single note owned by the logged-in user."""
    note = _get_owned_note(note_id)
    return render_template("notes/view.html", note=note)


@notes_bp.route("/<int:note_id>/edit", methods=["GET", "POST"])
@login_required
def edit_note(note_id: int):
    """Edit an existing note owned by the logged-in user."""
    note = _get_owned_note(note_id)

    if request.method == "POST":
        title = (request.form.get("title") or "").strip()
        content = (request.form.get("content") or "").strip()

        if not title or not content:
            flash("Both title and content are required.", "danger")
            return render_template(
                "notes/edit.html", note=note, title=title, content=content
            )

        if len(title) > 200:
            flash("Title cannot exceed 200 characters.", "danger")
            return render_template(
                "notes/edit.html", note=note, title=title, content=content
            )

        note.title = title
        note.content = content
        db.session.commit()

        flash("Note updated successfully.", "success")
        return redirect(url_for("notes.view_note", note_id=note.id))

    return render_template(
        "notes/edit.html", note=note, title=note.title, content=note.content
    )


@notes_bp.route("/<int:note_id>/delete", methods=["POST"])
@login_required
def delete_note(note_id: int):
    """Delete an existing note owned by the logged-in user."""
    note = _get_owned_note(note_id)
    db.session.delete(note)
    db.session.commit()

    flash("Note deleted successfully.", "info")
    return redirect(url_for("dashboard"))

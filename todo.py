from flask import Blueprint, render_template, request, redirect, url_for, flash, g, abort
from db import get_db


bp = Blueprint("todo", __name__, url_prefix="/todos")


def require_login():
    if g.get("user") is None:
        return False
    return True


@bp.route("/", methods=["GET"])
def list_todos():
    if not require_login():
        return redirect(url_for("auth.login"))
    db = get_db()
    todos = db.execute(
        """
        SELECT id, title, description, is_done, created_at
        FROM todos
        WHERE user_id = ?
        ORDER BY created_at DESC, id DESC
        """,
        (g.user["id"],),
    ).fetchall()
    return render_template("todos.html", todos=todos)


@bp.route("/add", methods=["POST"])
def add_todo():
    if not require_login():
        return redirect(url_for("auth.login"))
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    if not title:
        flash("Title is required.", "warning")
        return redirect(url_for("todo.list_todos"))
    db = get_db()
    db.execute(
        "INSERT INTO todos (user_id, title, description) VALUES (?, ?, ?)",
        (g.user["id"], title, description or None),
    )
    db.commit()
    flash("Task added.", "success")
    return redirect(url_for("todo.list_todos"))


@bp.route("/<int:todo_id>/toggle", methods=["POST"])
def toggle_todo(todo_id):
    if not require_login():
        return redirect(url_for("auth.login"))
    db = get_db()
    row = db.execute(
        "SELECT id, is_done FROM todos WHERE id = ? AND user_id = ?",
        (todo_id, g.user["id"]),
    ).fetchone()
    if row is None:
        abort(404)
    new_val = 0 if row["is_done"] else 1
    db.execute("UPDATE todos SET is_done = ? WHERE id = ?", (new_val, todo_id))
    db.commit()
    return redirect(url_for("todo.list_todos"))


@bp.route("/<int:todo_id>/delete", methods=["POST"])
def delete_todo(todo_id):
    if not require_login():
        return redirect(url_for("auth.login"))
    db = get_db()
    db.execute("DELETE FROM todos WHERE id = ? AND user_id = ?", (todo_id, g.user["id"]))
    db.commit()
    flash("Task deleted.", "info")
    return redirect(url_for("todo.list_todos"))


@bp.route("/<int:todo_id>/edit", methods=["GET", "POST"])
def edit_todo(todo_id):
    if not require_login():
        return redirect(url_for("auth.login"))
    db = get_db()
    todo = db.execute(
        "SELECT id, title, description, is_done FROM todos WHERE id = ? AND user_id = ?",
        (todo_id, g.user["id"]),
    ).fetchone()
    if todo is None:
        abort(404)

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        if not title:
            flash("Title is required.", "warning")
            return render_template("edit_todo.html", todo=todo)
        db.execute(
            "UPDATE todos SET title = ?, description = ? WHERE id = ?",
            (title, description or None, todo_id),
        )
        db.commit()
        flash("Task updated.", "success")
        return redirect(url_for("todo.list_todos"))

    return render_template("edit_todo.html", todo=todo)


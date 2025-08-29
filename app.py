from flask import Flask, redirect, url_for, g, session
from pathlib import Path
import os

from db import init_db, get_db, close_db
from auth import bp as auth_bp
from todo import bp as todo_bp


def create_app():
    app = Flask(__name__, static_folder="static", template_folder="templates")

    # Basic config
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-change-me")
    app.config["DATABASE"] = os.environ.get(
        "DATABASE",
        str(Path(__file__).parent.joinpath("app.db").resolve()),
    )

    # Ensure DB exists with required tables
    init_db(app)

    # Teardown DB connection per request
    app.teardown_appcontext(close_db)

    # Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(todo_bp)

    @app.before_request
    def load_logged_in_user():
        user_id = session.get("user_id")
        if user_id is None:
            g.user = None
        else:
            db = get_db()
            g.user = db.execute("SELECT id, username, created_at FROM users WHERE id = ?", (user_id,)).fetchone()

    @app.route("/")
    def index():
        if g.get("user"):
            return redirect(url_for("todo.list_todos"))
        return redirect(url_for("auth.login"))

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)


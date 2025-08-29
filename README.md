Modern To‑Do App (Flask + SQLite)

Features
- User registration and login (hashed passwords)
- Per-user to‑do lists (add, edit, toggle, delete)
- SQLite database (auto‑created)
- Clean Bootstrap 5 styling

Quickstart
1) Create a virtual environment and install deps

   macOS/Linux:
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt

   Windows (PowerShell):
   py -3 -m venv .venv
   .venv\\Scripts\\Activate.ps1
   pip install -r requirements.txt

2) Run the app

   python app.py

3) Open in your browser

   http://127.0.0.1:5000/

Configuration (optional)
- SECRET_KEY: set a custom session secret.
- DATABASE: custom path for the SQLite database file.

Examples:
  SECRET_KEY="change-me" DATABASE="/absolute/path/to/app.db" python app.py

Project Layout
- app.py: App factory, routes registration, session handling
- db.py: SQLite connection, schema creation
- auth.py: Register, login, logout
- todo.py: To‑do CRUD routes
- templates/: Jinja templates (Bootstrap 5)
- static/styles.css: Light custom styles

Notes
- The database tables are created automatically on first run.
- CSRF protection is not enabled by default for simplicity in local use.


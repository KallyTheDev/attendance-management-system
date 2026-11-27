# Attendance Management System (Web Version)

This is the browser-based version of the supplied Tkinter attendance application. It includes admin login, dashboard, student management, attendance marking by date, attendance records and CSV reports.

## Run locally

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. In the terminal run `python -m venv venv`.
4. Activate it: Windows PowerShell `venv\\Scripts\\Activate.ps1` (or macOS/Linux `source venv/bin/activate`).
5. Run `pip install -r requirements.txt`.
6. Run `python app.py`.
7. Open `http://127.0.0.1:5000`.

The app uses SQLite locally and creates `attendance.db` automatically. The first login is `admin` / `admin123`. Change these before using real student data.

## Deploy free on Render

A persistent external PostgreSQL database is required for a free Render web service because its local filesystem is temporary. Create a PostgreSQL database with a provider that offers a suitable free plan, copy its connection URL, and set it as `DATABASE_URL` in Render. Set `SECRET_KEY` to a long random value and set a strong `ADMIN_PASSWORD`. Deploy this folder from a GitHub repository with build command `pip install -r requirements.txt` and start command `gunicorn app:app`.

The supplied sample students and attendance entries are inserted automatically on the first empty database setup. The admin account is created from `ADMIN_USERNAME` and `ADMIN_PASSWORD` (defaults only intended for local testing).

## Important

This project contains sample data from the original desktop project. Replace or remove it before using the site with real student information. Do not use the default admin password on a public deployment.

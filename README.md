# HR Management System (HRMS) - Vercel Optimized

A lightweight Human Resource Management System built with Flask and SQLAlchemy, designed specifically for deployment on Vercel with a PostgreSQL database.

## Features
- **Dashboard**: Quick overview of employee and attendance counts.
- **Employee Management**: Add, view, and delete employee records.
- **Attendance Tracking**: Mark daily attendance (Present/Absent/Leave) for employees.
- **Vercel Ready**: Pre-configured with `vercel.json` and automatic DB URI handling.
- **Responsive UI**: Built with Bootstrap 5.

## Prerequisites
- Python 3.9 or higher
- A PostgreSQL database (e.g., Vercel Postgres, Neon, or Supabase)
- Vercel CLI (optional for local deployment)

## Installation & Local Setup

1.  **Extract the files** into a folder named `hrms-app`.
2.  **Open a terminal** inside that folder.
3.  **Create a virtual environment**:
    `python -m venv venv`
4.  **Activate it**:
    - Windows: `venv\Scripts\activate`
    - Mac/Linux: `source venv/bin/activate`
5.  **Install dependencies**:
    `pip install -r requirements.txt`
6.  **Run the application**:
    `python app.py`

The app will use a local SQLite database (`hrms_local.db`) for development if no `DATABASE_URL` enviroment variable is found. Access it at `http://127.0.0.1:5000`.

## Vercel Deployment

1.  **Prepare for Deployment**: ensure your code is in a GitHub repository.
2.  **Import to Vercel**: Connect your repo to Vercel.
3.  **Environment Variables**: In the Vercel project dashboard, go to **Settings > Environment Variables** and add:
    - `DATABASE_URL`: Your PostgreSQL connection string (e.g., `postgresql://user:pass@host/db`).
    - `SECRET_KEY`: Any random string for session security.
4.  **DB Initialization**: The app is configured to run `db.create_all()` automatically on startup.
5.  **Framework Preset**: Choose "Other" (the `vercel.json` handles the rest).

## Troubleshooting Common Issues

- **500 Internal Server Error**: 
    - Check Vercel logs. Often caused by an invalid `DATABASE_URL`.
    - Ensure your DB allows connections from all IPs or Vercel's IP range.
- **Column Not Found**: If you change the `models.py`, you may need to drop your existing tables and let `db.create_all()` recreate them, or use a migration tool like Flask-Migrate.
- **Postgres URL Scheme**: This app automatically converts `postgres://` to `postgresql://` provided by some hosting providers, so no manual URL modification is required.

## Project Structure
- `app.py`: Main routing and application initialization.
- `models.py`: Database schema definitions.
- `static/`: CSS and styling files.
- `templates/`: HTML templates using Jinja2 logic.
- `vercel.json`: Deployment instructions for Vercel.
- `requirements.txt`: Python package list.

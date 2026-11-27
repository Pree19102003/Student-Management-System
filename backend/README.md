# Student Management System - Backend API

This is the backend service for the **Student Management System** teaching project. It is built with **Python 3.13**, **Django 5.1**, and **Django REST Framework (DRF)**.

---

## 🏛️ Architecture Overview

- **Framework**: Django 5.1 + Django REST Framework
- **ORM**: Django ORM with automated migrations
- **Database**:
  - **Local Development**: Automatic SQLite fallback (`db.sqlite3`)
  - **Production**: Supabase PostgreSQL managed via `DATABASE_URL`
- **CORS**: `django-cors-headers` allowing local development servers and the production Netlify domain
- **Static Assets**: Handled by `whitenoise` for production on Render
- **Server**: Gunicorn WSGI server
- **Request Logging**: Custom `RequestLoggingMiddleware` that outputs student-friendly logs to the console and Render live dashboard

---

## 📂 Directory Layout

```
backend/
├── manage.py            # Django CLI utility
├── requirements.txt     # Python package dependencies
├── build.sh             # Automated build script for Render
├── render.yaml          # Render service blueprint
├── .env.example         # Environment variable template
├── config/
│   ├── settings.py      # Main project settings (DB fallback, CORS, logging)
│   ├── urls.py          # Root URL router
│   ├── wsgi.py          # WSGI entrypoint for Gunicorn
│   ├── asgi.py          # ASGI entrypoint
│   └── middleware.py    # Request logging middleware
└── students/
    ├── models.py        # Student database model
    ├── serializers.py   # DRF serialization & input validation
    ├── views.py         # Health check, CRUD ViewSet, and Dashboard statistics
    ├── urls.py          # API route definitions
    ├── admin.py         # Django Admin registration
    ├── tests.py         # Automated test cases
    └── migrations/      # Django schema migrations
```

---

## 🔌 API Endpoints Summary

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | API Root Welcome & Endpoint Index |
| `GET` | `/api/health/` | Server & Database connectivity health check |
| `GET` | `/api/dashboard/stats/` | Dashboard metrics (totals, dept breakdown, recent 5) |
| `GET` | `/api/students/` | List students (supports `?search=` and `?department=`) |
| `POST` | `/api/students/` | Create a new student record |
| `GET` | `/api/students/<id>/` | Retrieve details for a single student |
| `PUT` | `/api/students/<id>/` | Replace/Update complete student record |
| `PATCH` | `/api/students/<id>/` | Partially update student fields |
| `DELETE` | `/api/students/<id>/` | Delete student record |
| `GET/POST` | `/admin/` | Django Administration Panel |

---

## 🛠️ Local Development Quickstart

### 1. Create and Activate Virtual Environment (Windows)
```powershell
# Open PowerShell in the backend directory
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Initialize Local Database
```powershell
# Apply initial migrations to local SQLite
python manage.py migrate

# (Optional) Create an admin superuser
python manage.py createsuperuser
```

### 4. Run the Development Server
```powershell
python manage.py runserver
```
The API is now running at `http://127.0.0.1:8000/`.

---

## 🧪 Running Automated Tests
```powershell
python manage.py test students
```
All tests run against an isolated temporary test database and will never touch or modify your production Supabase database.

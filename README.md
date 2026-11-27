# Student Management System (Django + Supabase + Render + Netlify)

A complete, production-ready full-stack web application designed as an educational reference architecture for college students and instructors. It demonstrates the complete modern web development and deployment lifecycle: from local full-stack development to Git version control, Supabase cloud PostgreSQL, automated Django migrations, Render cloud deployment with live request logs, Netlify static hosting, and CORS-secured client-server communication.

---

## 🌟 Key Features

- **Institutional Dashboard**: Aggregated student metrics, department distribution bars, academic year breakdown, and recent student enrollments.
- **Student Directory**: Interactive student records table with real-time search, department filtering, and pagination badges.
- **Full CRUD Operations**:
  - Add new students with field-level validation.
  - View comprehensive student profiles in dedicated modal windows.
  - Edit existing records (PUT/PATCH).
  - Delete records with confirmation safeguards.
- **Live Health Monitoring**: Interactive connection status indicator in the UI verifying backend availability and active database engine.
- **Dual Database Support**:
  - **Local Development**: Built-in SQLite (`db.sqlite3`) for instant zero-configuration setup.
  - **Cloud Production**: Supabase PostgreSQL configured via environment variables.
- **Educational Request Logging**: Custom backend middleware that logs incoming HTTP methods, paths, status codes, response durations, and client IPs for classroom inspection on Render.
- **Automated Deployments**:
  - Backend on **Render** (via `render.yaml` & `build.sh` with automated `python manage.py migrate`).
  - Frontend on **Netlify** (via `netlify.toml`).

---

## 🏗️ Technology Stack

| Layer | Technologies | Purpose |
|---|---|---|
| **Frontend** | HTML5, CSS3, Vanilla JavaScript (ES6+), Fetch API | Pure web fundamentals; no React/Node.js required |
| **Backend** | Python 3.13, Django 5.1, Django REST Framework | Robust RESTful API endpoints and data validation |
| **Database** | Supabase PostgreSQL, SQLite (local fallback), Django ORM | Relational data management & automated schema migrations |
| **Hosting (Backend)** | Render (Web Service), Gunicorn WSGI, WhiteNoise | Cloud backend with automated build and migration pipeline |
| **Hosting (Frontend)** | Netlify | Global CDN static hosting for HTML/CSS/JS assets |
| **Version Control** | Git, GitHub | Source control and deployment webhook triggers |

---

## 📂 Project Architecture

```
student-management-system/
├── .gitignore               # Comprehensive Git exclusions for Python, venvs, and secrets
├── README.md                # Project overview and reference manual
├── LOCAL_SETUP_GUIDE.md     # Step-by-step Windows setup guide for students
├── DEPLOYMENT_GUIDE.md      # Complete cloud deployment guide (Supabase + Render + Netlify)
├── TEACHING_DEMO.md         # 10 classroom demonstration scripts for instructors
│
├── frontend/                # Client-Side Application (HTML5 / CSS3 / Vanilla JS)
│   ├── index.html           # Institutional dashboard
│   ├── students.html        # Student directory with search, filter, and modals
│   ├── netlify.toml         # Netlify deployment configuration & security headers
│   ├── README.md            # Frontend documentation & Live Server instructions
│   ├── css/
│   │   └── style.css        # Custom responsive CSS design system
│   └── js/
│       ├── config.js        # Centralized API base URL configuration
│       ├── api.js           # Reusable Fetch API client with structured error handling
│       ├── dashboard.js     # Dashboard metrics controller
│       └── students.js      # Student directory CRUD controller
│
└── backend/                 # Server-Side Application (Django 5.1 + DRF)
    ├── manage.py            # Django administrative command-line utility
    ├── requirements.txt     # Python dependencies
    ├── build.sh             # Render automated build & migration script
    ├── render.yaml          # Render infrastructure blueprint
    ├── .env.example         # Environment variables template
    ├── README.md            # Backend architecture documentation
    ├── config/
    │   ├── settings.py      # Django settings (DB fallback, CORS, WhiteNoise, Logging)
    │   ├── urls.py          # Root URL router
    │   ├── wsgi.py          # Gunicorn WSGI entrypoint
    │   ├── asgi.py          # ASGI entrypoint
    │   └── middleware.py    # Custom request logging middleware
    └── students/
        ├── models.py        # Student database model
        ├── serializers.py   # DRF serialization and input validation rules
        ├── views.py         # Health check, Student CRUD ViewSet, Dashboard statistics
        ├── urls.py          # App route definitions
        ├── admin.py         # Django Admin registration
        ├── tests.py         # Automated API test suite
        └── migrations/      # Django ORM migration files
```

---

## 🚀 Quickstart: Running Locally

### 1. Set Up the Backend
Open a terminal in the `backend/` directory:
```powershell
# Create and activate a Python virtual environment (Windows)
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install requirements
pip install -r requirements.txt

# Apply migrations to local SQLite database
python manage.py migrate

# (Optional) Run automated tests
python manage.py test students

# Start the Django development server
python manage.py runserver
```
The backend API is now running at `http://127.0.0.1:8000/`.

### 2. Set Up the Frontend
Open another terminal in the `frontend/` directory:
```powershell
# Using Python's built-in web server
python -m http.server 5500
```
Open your browser and visit: `http://127.0.0.1:5500/`

*(Alternatively, open `frontend/index.html` in VS Code and use the **Live Server** extension).*

---

## 🔌 API Endpoints Reference

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | API Root Welcome and service summary |
| `GET` | `/api/health/` | Server & active database connectivity check |
| `GET` | `/api/dashboard/stats/` | Dashboard metrics (total, dept counts, recent 5) |
| `GET` | `/api/students/` | List students (supports `?search=` and `?department=`) |
| `POST` | `/api/students/` | Create a new student record |
| `GET` | `/api/students/<id>/` | Retrieve details for a specific student |
| `PUT` | `/api/students/<id>/` | Complete update of a student record |
| `PATCH` | `/api/students/<id>/` | Partial update of student fields |
| `DELETE` | `/api/students/<id>/` | Remove student record |
| `GET/POST`| `/admin/` | Django Administration Portal |

---

## 🧑‍🏫 Classroom Git Workflow Reference

Here are standard Git commands for students learning version control with this project:

```bash
# 1. Check repository status
git status

# 2. Stage all modifications
git add .

# 3. Create a descriptive commit
git commit -m "feat: implement student search and filtering"

# 4. View existing branches
git branch

# 5. Create and switch to a feature branch
git switch -c feature/student-search

# 6. Switch back to main branch
git switch main

# 7. Push branch to GitHub
git push -u origin feature/student-search

# 8. Pull latest changes from remote
git pull origin main
```

---

## 📚 Detailed Documentation

- **[Windows Local Setup Guide](LOCAL_SETUP_GUIDE.md)**: Detailed step-by-step instructions for installing Python, configuring virtual environments, running migrations, and launching servers on Windows.
- **[Cloud Deployment Guide](DEPLOYMENT_GUIDE.md)**: Comprehensive A-to-V walkthrough covering Supabase PostgreSQL, GitHub repository setup, Render backend deployment, automated migrations, Netlify static hosting, and monitoring live logs.
- **[Classroom Teaching Demonstrations](TEACHING_DEMO.md)**: 10 structured classroom demonstration scripts for instructors with action steps, expected student observations, core concepts, and verification results.

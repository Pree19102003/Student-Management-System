"""
Django settings for Student Management System project.
Configured for local development (SQLite fallback) and production (Supabase PostgreSQL + Render).
"""

import os
from pathlib import Path
from dotenv import load_dotenv
import dj_database_url

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Load local environment variables from .env file if it exists
load_dotenv(BASE_DIR / ".env")

# ==============================================================================
# Security Settings
# ==============================================================================
SECRET_KEY = os.environ.get(
    "SECRET_KEY",
    "django-insecure-dev-key-for-local-teaching-use-only-replace-in-production",
)

DEBUG = os.environ.get("DEBUG", "True").strip().lower() in ("true", "1", "yes")

# Allowed Hosts: Parse comma-separated list from environment
allowed_hosts_env = os.environ.get("ALLOWED_HOSTS", "localhost,127.0.0.1")
ALLOWED_HOSTS = [host.strip() for host in allowed_hosts_env.split(",") if host.strip()]

# In local development mode, ensure localhost and 127.0.0.1 are always available
if DEBUG:
    for default_host in ["localhost", "127.0.0.1", "[::1]"]:
        if default_host not in ALLOWED_HOSTS:
            ALLOWED_HOSTS.append(default_host)

# ==============================================================================
# Application Definition
# ==============================================================================
INSTALLED_APPS = [
    # Built-in Django Applications
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Third-Party Packages
    "rest_framework",
    "corsheaders",
    # Local Student Management App
    "students.apps.StudentsConfig",
]

MIDDLEWARE = [
    # CORS Middleware must be placed before CommonMiddleware
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    # WhiteNoise serves static files efficiently in production on Render
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    # Custom Teaching Middleware: Logs incoming HTTP requests and response metrics
    "config.middleware.RequestLoggingMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

# ==============================================================================
# Database Configuration (Supabase PostgreSQL with SQLite local fallback)
# ==============================================================================
# Teaching Note:
# When DATABASE_URL is set (e.g., pointing to Supabase PostgreSQL), dj_database_url
# parses the URI into Django's DATABASES configuration dictionary.
# If DATABASE_URL is empty or missing, it gracefully falls back to local SQLite.
# ==============================================================================
database_url = os.environ.get("DATABASE_URL", "").strip()

if database_url:
    DATABASES = {
        "default": dj_database_url.config(
            default=database_url,
            conn_max_age=600,
            conn_health_checks=True,
        )
    }
    print("[DATABASE] Configured PostgreSQL via DATABASE_URL (Supabase/External).")
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }
    print("[DATABASE] DATABASE_URL not set. Falling back to local SQLite (db.sqlite3).")

# ==============================================================================
# Password Validation
# ==============================================================================
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# ==============================================================================
# Internationalization
# ==============================================================================
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

# ==============================================================================
# Static Files (CSS, JavaScript, Images)
# ==============================================================================
STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

# WhiteNoise storage configuration with compression and cache-busting
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ==============================================================================
# CORS (Cross-Origin Resource Sharing) Configuration
# ==============================================================================
# Teaching Note:
# The frontend (Netlify or local Live Server) runs on a different port/domain
# than the Django backend (Render or localhost:8000).
# CORS headers allow the browser to safely exchange JSON data across origins.
# ==============================================================================
cors_origins_env = os.environ.get(
    "CORS_ALLOWED_ORIGINS",
    "http://localhost:5500,http://127.0.0.1:5500,http://localhost:3000,http://127.0.0.1:3000",
)
CORS_ALLOWED_ORIGINS = [
    origin.strip() for origin in cors_origins_env.split(",") if origin.strip()
]

# Allow local file:// access if running frontend directly without a server in dev
CORS_ALLOW_ALL_ORIGINS = False
CORS_ALLOW_CREDENTIALS = True

# ==============================================================================
# Django REST Framework Settings
# ==============================================================================
REST_FRAMEWORK = {
    "DEFAULT_RENDERER_CLASSES": [
        "rest_framework.renderers.JSONRenderer",
        "rest_framework.renderers.BrowsableAPIRenderer",
    ],
    "DEFAULT_PARSER_CLASSES": [
        "rest_framework.parsers.JSONParser",
        "rest_framework.parsers.FormParser",
        "rest_framework.parsers.MultiPartParser",
    ],
    "DATETIME_FORMAT": "%Y-%m-%dT%H:%M:%SZ",
}

# ==============================================================================
# Logging Configuration
# ==============================================================================
# Clear, informative console logging designed for classroom demonstration
# and inspecting live logs on the Render dashboard.
# ==============================================================================
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "standard": {
            "format": "[%(asctime)s] [%(levelname)s] [%(name)s]: %(message)s",
            "datefmt": "%Y-%m-%d %H:%M:%S",
        },
        "request_log": {
            "format": "[%(asctime)s] [HTTP] %(message)s",
            "datefmt": "%Y-%m-%d %H:%M:%S",
        },
    },
    "handlers": {
        "console": {
            "level": "INFO",
            "class": "logging.StreamHandler",
            "formatter": "standard",
        },
        "request_console": {
            "level": "INFO",
            "class": "logging.StreamHandler",
            "formatter": "request_log",
        },
    },
    "loggers": {
        "django": {
            "handlers": ["console"],
            "level": "INFO",
            "propagate": False,
        },
        "django.request": {
            "handlers": ["console"],
            "level": "WARNING",
            "propagate": False,
        },
        "students": {
            "handlers": ["console"],
            "level": "INFO",
            "propagate": False,
        },
        "config.middleware": {
            "handlers": ["request_console"],
            "level": "INFO",
            "propagate": False,
        },
    },
}

"""
WSGI config for Student Management System project.
It exposes the WSGI callable as a module-level variable named ``application``.
Used by Gunicorn in production on Render.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

application = get_wsgi_application()

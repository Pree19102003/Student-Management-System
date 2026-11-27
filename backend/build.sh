#!/usr/bin/env bash
# ==============================================================================
# Render Build Script (build.sh)
# ==============================================================================
# This script is executed automatically by Render during each deployment build.
# It prepares the Python environment, collects static files, and executes
# Django database migrations against the configured PostgreSQL database.
# ==============================================================================

# Exit immediately if any command returns a non-zero exit status (prevents silent failures)
set -o errexit

echo "=========================================="
echo " Starting Render Deployment Build Process "
echo "=========================================="

echo "Step 1: Upgrading pip and installing Python dependencies..."
python -m pip install --upgrade pip
pip install -r requirements.txt

echo "Step 2: Collecting static files for WhiteNoise..."
python manage.py collectstatic --no-input

echo "Step 3: Applying database migrations..."
python manage.py migrate

echo "=========================================="
echo " Build and Migrations Completed Successfully! "
echo "=========================================="

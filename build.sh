#!/usr/bin/env bash
# build.sh - Render deployment build script
# This script is executed during the Render build phase.

set -o errexit  # exit on error

# Install dependencies
pip install -r requirements.txt

# Collect static files
python manage.py collectstatic --no-input

# Apply database migrations
python manage.py migrate
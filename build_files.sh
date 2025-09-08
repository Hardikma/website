#!/usr/bin/env bash
set -e

# install should be handled by Vercel automatically, but being explicit helps on some setups
pip install -r requirements.txt

# ensure env var DJANGO_SETTINGS_MODULE is set (Vercel sets build-time envs in Project Settings)
export DJANGO_SETTINGS_MODULE=${DJANGO_SETTINGS_MODULE:-"myproject.settings"}

# run migrations (only if you have a remote DB configured)
python manage.py migrate --noinput || true

# collect static files
python manage.py collectstatic --noinput --clear

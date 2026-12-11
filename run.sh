#!/bin/sh
set -e

echo "running migrations..."
alembic upgrade head

echo "starting app..."
exec fastapi run --host 0.0.0.0 --port 8000

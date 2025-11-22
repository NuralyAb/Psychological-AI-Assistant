#!/bin/bash
# Script to run backend

# Wait for postgres
echo "Waiting for PostgreSQL..."
while ! nc -z postgres 5432; do
  sleep 0.1
done
echo "PostgreSQL started"

# Run migrations or init DB
python init_db.py || echo "DB init failed or already initialized"

# Run server
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload


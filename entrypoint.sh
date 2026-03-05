#!/bin/sh
set -e  # Exit on any error

echo "=== Starting entrypoint script ==="

# Wait for PostgreSQL
echo "Waiting for PostgreSQL to be ready..."
while ! nc -z db 5432; do
  echo "Waiting for database connection..."
  sleep 1
done
echo "PostgreSQL is ready!"

# Run migrations
echo "Running database migrations..."
python manage.py migrate --noinput
echo "Migrations completed"

# Create superuser if it doesn't exist (optional)
echo "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.filter(username='admin').exists() or User.objects.create_superuser('admin', 'admin@example.com', 'adminpassword')" | python manage.py shell || true

# Start server
echo "Starting Django development server..."
exec python manage.py runserver 0.0.0.0:8000
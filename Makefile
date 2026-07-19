.PHONY: install backend frontend migrate clean

# Install all dependencies (backend + frontend)
install:
	uv sync
	cd frontend && npm install

# Start backend server
backend:
	cd backend && uv run python manage.py runserver 0.0.0.0:8000

# Start frontend dev server
frontend:
	cd frontend && npm run dev

# Run database migrations
migrate:
	cd backend && uv run python manage.py makemigrations && uv run python manage.py migrate

# Clean generated files
clean:
	rm -rf .venv backend/db.sqlite3 media/screenshots/*
	cd frontend && rm -rf node_modules dist

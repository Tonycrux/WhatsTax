# Quick Start Guide - WhatsApp Tax Assistant

This guide will help you get the development environment up and running quickly.

## 🚀 Fast Setup (Using Docker - Recommended)

### 1. Prerequisites
- Docker Desktop installed and running
- Git

### 2. Clone and Setup

```bash
# Clone the repository
cd WhatsTax

# Copy environment file
cp .env.example .env

# Edit .env and add your API keys (Twilio, OpenAI, etc.)
# You can leave DATABASE_URL as is - Docker will handle it
```

### 3. Start Development Environment

```bash
# Start all services (PostgreSQL, Redis, pgAdmin, App)
docker-compose -f docker-compose.dev.yml up --build
```

Wait for the services to start. The app will automatically:
- Run database migrations
- Start the FastAPI server with hot-reload

### 4. Access Your Services

- **API**: http://localhost:8001
- **API Docs**: http://localhost:8001/docs
- **pgAdmin**: http://localhost:5050
  - Email: `admin@example.com`
  - Password: `admin`
- **PostgreSQL**: `localhost:5432`
  - User: `whatstax`
  - Password: `whatstax123`
  - Database: `whatstax_db`

### 5. Test It Works

Open http://localhost:8001 - you should see:
```json
{
  "status": "ok",
  "service": "WhatsApp Tax Assistant",
  "version": "0.1.0"
}
```

## 💻 Local Setup (Without Docker)

### 1. Prerequisites
- Python 3.10+
- PostgreSQL 16
- Redis
- PDM

### 2. Install Dependencies

```bash
# Install PDM
pip install pdm

# Install project dependencies
pdm install -d
```

### 3. Setup Database

```bash
# Create PostgreSQL database
createdb whatstax_db

# Update .env with your database credentials
DATABASE_URL=postgresql://youruser:yourpass@localhost:5432/whatstax_db
```

### 4. Run Migrations

```bash
pdm run migrate
```

### 5. Start Development Server

```bash
pdm run dev
```

Visit http://localhost:8000

## 🧪 Running Tests

```bash
# With Docker
docker-compose -f docker-compose.dev.yml exec app pdm run test

# Without Docker
pdm run test

# With coverage
pdm run test-cov
```

## 🗃️ Common Development Tasks

### Database Migrations

```bash
# Create a new migration
pdm run makemigrations "description of changes"

# Apply migrations
pdm run migrate

# Rollback
pdm run downgrade
```

### Code Quality

```bash
# Format code
pdm run format

# Lint code
pdm run lint

# Type check
pdm run type-check
```

### Docker Commands

```bash
# View logs
docker-compose -f docker-compose.dev.yml logs -f

# Stop services
docker-compose -f docker-compose.dev.yml down

# Restart a service
docker-compose -f docker-compose.dev.yml restart app

# Run commands in container
docker-compose -f docker-compose.dev.yml exec app pdm run test
```

## 🐛 Troubleshooting

### Port Already in Use

If ports 5432, 6379, 5050, or 8000 are in use:

```bash
# Stop conflicting services
# On Windows
net stop postgresql-x64-16

# On Mac/Linux
sudo service postgresql stop
sudo service redis stop

# Or change ports in docker-compose.dev.yml
```

### Database Connection Issues

```bash
# Reset database
docker-compose -f docker-compose.dev.yml down -v
docker-compose -f docker-compose.dev.yml up --build
```

### Import Errors

```bash
# Ensure you're in the project root
cd WhatsTax

# Reinstall dependencies
pdm install -d
```

## 📚 Next Steps

1. Read [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines
2. Check the [main README](README.md) for detailed documentation
3. Explore the API docs at http://localhost:8000/docs
4. Start implementing features!

## 🔗 Useful Links

- FastAPI Docs: https://fastapi.tiangolo.com/
- Alembic Docs: https://alembic.sqlalchemy.org/
- PDM Docs: https://pdm.fming.dev/
- PostgreSQL Docs: https://www.postgresql.org/docs/

---

Happy coding! 🎉

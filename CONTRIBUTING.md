# Contributing to WhatsApp Tax Assistant

Thank you for your interest in contributing to the WhatsApp Tax Assistant! This document provides guidelines and instructions for contributing to the project.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)
- [Project Structure](#project-structure)

## 🤝 Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive feedback
- Prioritize the community and project goals

## 🚀 Getting Started

### 1. Fork and Clone

```bash
git clone https://github.com/yourusername/WhatsTax.git
cd WhatsTax
```

### 2. Set Up Development Environment

```bash
# Install PDM
pip install pdm

# Install dependencies (including dev dependencies)
pdm install -d

# Copy environment variables
cp .env.example .env
# Edit .env with your test credentials
```

### 3. Set Up Local Database (Option 1: Docker - Recommended)

```bash
# Start all development services (PostgreSQL, Redis, pgAdmin)
docker-compose -f docker-compose.dev.yml up -d

# Run migrations
pdm run migrate
```

Access:
- pgAdmin: `http://localhost:5050` (admin@example.com / admin)
- PostgreSQL: `localhost:5432` (whatstax / whatstax123)
- Redis: `localhost:6379` (password: whatstax123)

### 3. Set Up Local Database (Option 2: Local PostgreSQL)

```bash
# Install PostgreSQL 16 locally
# Create database
createdb whatstax_db

# Update .env with your local credentials
DATABASE_URL=postgresql://user:password@localhost:5432/whatstax_db

# Run migrations
pdm run migrate
```

### 4. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Branch naming conventions:
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation updates
- `refactor/` - Code refactoring
- `test/` - Test additions or modifications

## 🔄 Development Workflow

### Running the Development Server

```bash
pdm run dev
```

The server will start at `http://localhost:8000` with auto-reload enabled.

### Using Docker for Development

```bash
# Start all services
docker-compose -f docker-compose.dev.yml up

# View logs
docker-compose -f docker-compose.dev.yml logs -f app

# Stop services
docker-compose -f docker-compose.dev.yml down

# Rebuild after dependency changes
docker-compose -f docker-compose.dev.yml up --build
```

This will start:
- FastAPI application on port 8000
- PostgreSQL on port 5432
- Redis on port 6379
- pgAdmin on port 5050

## 📝 Coding Standards

### Python Style Guide

We follow **PEP 8** standards with some modifications:

- Line length: 88 characters (Black default)
- Use type hints where possible
- Write docstrings for all public functions and classes
- Use meaningful variable and function names

### Code Formatting

We use **Black** for automatic code formatting:

```bash
# Format your code
pdm run format

# Check formatting (CI/CD)
pdm run format-check
```

### Linting

We use **Ruff** for linting:

```bash
pdm run lint
```

### Type Checking

We use **MyPy** for static type checking:

```bash
pdm run type-check
```

### Docstring Format

Use Google-style docstrings:

```python
def calculate_tax(income: Decimal, deductions: Decimal) -> Decimal:
    """
    Calculate tax liability based on NTA 2025 standards.
    
    Args:
        income: Gross monthly income
        deductions: Total monthly deductions
        
    Returns:
        Tax payable amount
        
    Raises:
        ValueError: If income or deductions are negative
    """
    pass
```

## 🧪 Testing

### Running Tests

```bash
# Run all tests
pdm run test

# Run with coverage
pdm run test-cov

# Run specific test file
pdm run pytest tests/test_tax_engine/test_calculator.py -v

# Run specific test function
pdm run pytest tests/test_tax_engine/test_calculator.py::test_rent_relief_within_cap -v
```

### Writing Tests

- Place tests in the appropriate directory under `tests/`
- Name test files as `test_*.py`
- Name test functions as `test_*`
- Use fixtures from `conftest.py`
- Aim for >80% code coverage

Example test:

```python
import pytest
from decimal import Decimal
from whatstax.tax_engine import TaxCalculator

def test_calculate_rent_relief():
    """Test rent relief calculation."""
    calculator = TaxCalculator()
    result = calculator.calculate_rent_relief(Decimal("1200000"))
    assert result == Decimal("20000")
```

### Test Coverage Requirements

- New features must include tests
- Bug fixes should include regression tests
- Aim for at least 80% coverage on new code

## �️ Database Migrations

### Working with Alembic

When you modify database models, create a migration:

```bash
# Create a new migration
pdm run makemigrations "describe your changes"

# Review the generated migration in alembic/versions/
# Edit if necessary

# Apply the migration
pdm run migrate

# If you need to rollback
pdm run downgrade
```

### Migration Best Practices

1. **Review Generated Migrations**: Always review auto-generated migrations before applying
2. **Test Migrations**: Test both upgrade and downgrade paths
3. **Keep Migrations Small**: One logical change per migration
4. **Add Data Migrations Carefully**: Be mindful of data migrations in production
5. **Never Edit Applied Migrations**: Create a new migration to fix issues

### Migration Workflow Example

```bash
# 1. Make changes to your models in database/models.py
# 2. Generate migration
pdm run makemigrations "add user preferences table"

# 3. Review the generated file in alembic/versions/
# 4. Test the migration
- `migration:` - Database migration changes
pdm run migrate

# 5. Test your changes
pdm run test

# 6. If issues, rollback and fix
pdm run downgrade
# Make corrections
pdm run makemigrations "add user preferences table - fixed"
pdm run migrate
```

## �🔍 Pull Request Process

### Before Submitting

1. **Update your branch**

```bash
git fetch origin
git rebase origin/main
```

2. **Run all checks**

```bash
pdm run format
pdm run lint
pdm run type-check
pdm run test
```

3. **Commit your changes**

Use clear, descriptive commit messages:

```bash
git commit -m "feat: add rent relief calculation per NTA 2025"
git commit -m "fix: correct tax band threshold for high earners"
git commit -m "docs: update API endpoint documentation"
```

Commit message prefixes:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `test:` - Test additions or updates
- `refactor:` - Code refactoring
- `chore:` - Maintenance tasks

### Submitting the PR

1. Push your branch:

```bash
git push origin feature/your-feature-name
```

2. Open a Pull Request on GitHub

3. Fill out the PR template:
   - Description of changes
   - Related issue number (if applicable)
   - Testing performed
   - Screenshots (if UI changes)

### PR Review Process

- At least one maintainer review required
- All CI checks must pass
- Address review comments
- Keep the PR focused on a single feature/fix

## 🏗️ Project Structure

### Module Organization

```
src/whatstax/
├── webhooks/      # Handle external API webhooks
├── tax_engine/    # Tax calculation logic (pure business logic)
├── nlp/           # Natural language processing
├── database/      # Database models and client

alembic/          # Database migrations
├── versions/     # Migration files
├── env.py       # Migration environment
└── script.py.mako # Migration template
└── session/       # Session state management
```

### Module Guidelines

- **webhooks/**: Handle HTTP requests/responses only, delegate business logic
- **tax_engine/**: Pure functions, no external dependencies, fully tested
- **nlp/**: OpenAI integration, transaction parsing
- **database/**: Supabase interactions, data models
- **session/**: Redis-based state management
unit/`
4. If database changes are needed, create a migration
5. Update this documentation

## 🐳 Docker Development

### Development Compose File

Use `docker-compose.dev.yml` for development:

```bash
# Start services
docker-compose -f docker-compose.dev.yml up

# Run commands in the app container
docker-compose -f docker-compose.dev.yml exec app pdm run test
docker-compose -f docker-compose.dev.yml exec app pdm run migrate

# View logs
docker-compose -f docker-compose.dev.yml logs -f app

# Rebuild after changes
docker-compose -f docker-compose.dev.yml up --build
```

### Docker Configuration Files

- `docker-compose.yml` - Production setup (app only, needs external DB/Redis)
- `docker-compose.dev.yml` - Full development setup (use this)
- `Dockerfile` - Application container definition
- `docker/pgadmin/servers.json` - pgAdmin server configur

1. Create module directory under `src/whatstax/`
2. Add `__init__.py` with public API exports
- [Alembic Documentation](https://alembic.sqlalchemy.org/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
3. Create corresponding test directory under `tests/`
4. Update this documentation

## 🐛 Reporting Bugs

When reporting bugs, include:

- Python version
- Operating system
- Steps to reproduce
- Expected vs actual behavior
- Error messages and stack traces
- Relevant environment variables (without sensitive values)

## 💡 Suggesting Features

When suggesting features:

- Check if it aligns with NTA 2025 standards
- Explain the use case
- Consider the impact on existing functionality
- Propose an implementation approach (optional)

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [PDM Documentation](https://pdm.fming.dev/)
- [Nigeria Tax Act 2025](https://firs.gov.ng/) (Official FIRS website)
- [Twilio WhatsApp API](https://www.twilio.com/docs/whatsapp)

## 🙏 Recognition

Contributors will be recognized in:
- GitHub contributors page
- Release notes
- Project README

Thank you for contributing to making tax compliance easier for Nigerians! 🇳🇬

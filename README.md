# WhatsApp Tax Assistant 🇳🇬

An AI-powered WhatsApp bot that simplifies personal and small business tax management in Nigeria, compliant with the **Nigeria Tax Act (NTA) 2025**.

## 📋 Overview

The WhatsApp Tax Assistant is a conversational agent that helps Nigerians track income and expenses in real-time, automatically calculates tax liabilities according to NTA 2025 standards, and provides professional monthly tax reports—all through WhatsApp.

### Key Features

- 💬 **Zero-Interface**: Works entirely through WhatsApp—no app downloads required
- 🤖 **AI-Powered**: Uses GPT-4 to parse natural language transactions
- 📊 **NTA 2025 Compliant**: Implements the latest tax bands, rent relief, and progressive taxation
- 📈 **Real-Time Tracking**: Log income and expenses as they happen
- 📄 **Professional Reports**: Generate detailed monthly tax breakdowns

### Target Audience

1. **Freelancers & Remote Workers**: Tracking deductible business expenses
2. **Small Business Owners**: Streamlining records for tax compliance
3. **Salaried Professionals**: Optimizing tax take-home via accurate declarations

## 🏗️ Tech Stack

- **Backend**: FastAPI (Python 3.10+)
- **Database**: PostgreSQL (local) / Supabase (production)
- **Cache/Session**: Redis
- **NLP**: OpenAI GPT-4o-mini
- **Messaging**: Twilio WhatsApp API
- **Migrations**: Alembic

## 🏗️ Project Structure

```
WhatsTax/
├── src/
│   └── whatstax/
│       ├── main.py              # FastAPI application entry point
│       ├── config.py            # Configuration management
│       ├── webhooks/            # Twilio webhook handlers
│       ├── tax_engine/          # NTA 2025 tax calculation logic
│       ├── nlp/                 # OpenAI transaction parsing
│       ├── database/            # Supabase models and client
│       └── session/             # Redis session management
├── tests/
│   └── unit/                    # Unit tests
├── alembic/                     # Database migrations
│   ├── versions/                # Migration files
│   └── env.py                   # Migration environment
├── docker/                      # Docker configuration files
│   └── pgadmin/                 # pgAdmin pre-config
├── docker-compose.yml           # Production Docker setup (app only)
├── docker-compose.dev.yml       # Development Docker setup (use this)
├── alembic.ini                  # Alembic configuration
├── pyproject.toml              # PDM configuration
└── README.md                   # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- [PDM](https://pdm.fming.dev/) package manager
- Docker & Docker Compose (for local development)
- PostgreSQL 16 (optional, if not using Docker)

### Installation

1. **Clone the repository**

```bash
cd WhatsTax
```

2. **Install PDM** (if not already installed)

```bash
pip install pdm
```

3. **Install dependencies**

```bash
pdm install
```

4. **Set up environment variables**

```bash
cp .env.example .env
```

Edit `.env` and add your actual credentials:
- Twilio credentials
- OpenAI API key
- Supabase URL and key (for production)
- Database passwords (change the defaults!)
- Redis password (change the default!)

⚠️ **Security Note:** NEVER commit your `.env` file! Always use strong, unique passwords.

**Generate strong passwords:**
```bash
# For PostgreSQL
openssl rand -base64 32

# For Redis  
openssl rand -base64 32
```

5. **Run database migrations**

```bash
pdm run migrate
```

6. **Run locally** (without Docker)

```bash
pdm run dev
```

The API will be available at `http://localhost:8000`

### Using Docker (Development)

**Recommended for development** - Includes PostgreSQL, Redis, and pgAdmin:

1. **Set up environment variables**

```bash
cp .env.example .env
# Edit .env and set strong passwords (change the defaults!)
```

2. **Start all services**

```bash
docker-compose -f docker-compose.dev.yml up --build
```

2. **Access the services**

- API: `http://localhost:8001`
- Health Check: `http://localhost:8001/health`
- API Docs: `http://localhost:8001/docs`
- pgAdmin: `http://localhost:5050` (Email and password from your `.env` file)
- PostgreSQL: `localhost:5432` (Credentials from your `.env` file)
- Redis: `localhost:6379` (Password from your `.env` file)

3. **Stop services**

```bash
docker-compose -f docker-compose.dev.yml down
```

### Using Docker (Minimal)

**For production** - Minimal setup with app only (requires external database and Redis):

```bash
docker-compose up --build
```

The API will be available at `http://localhost:8001`

## 🧪 Testing

Run the test suite:

```bash
pdm run test
```

Run tests with coverage:

```bash
pdm run test-cov
```

## 🛠️ Development

### Available Commands

```bash
pdm run dev          # Start development server with auto-reload
pdm run start        # Start production server
pdm run test         # Run tests
pdm run test-cov     # Run tests with coverage report
pdm run lint         # Lint code with ruff
pdm run format       # Format code with black
pdm run format-check # Check code formatting
pdm run type-check   # Type check with mypy
pdm run migrate      # Run database migrations
pdm run makemigrations "message"  # Create new migration
pdm run downgrade    # Rollback last migration
```

### Code Quality

The project uses:
- **Black** for code formatting
- **Ruff** for linting
- **MyPy** for type checking
- **Pytest** for testing
- **Alembic** for database migrations

## 📡 API Endpoints

### Health Checks

- `GET /` - Basic health check
- `GET /health` - Detailed health check

### Webhooks

- `POST /webhooks/twilio` - Receive WhatsApp messages from Twilio

## 🧮 Tax Calculation (NTA 2025)

The bot implements Nigeria's progressive tax system:

| Annual Income Range | Monthly Range | Tax Rate |
|---------------------|---------------|----------|
| First ₦800,000 | First ₦66,667 | 0% (Tax-Free) |
| Next ₦2,200,000 | Next ₦183,333 | 15% |
| Next ₦9,000,000 | Next ₦750,000 | 18% |
| Next ₦13,000,000 | Next ₦1,083,333 | 21% |
| Next ₦25,000,000 | Next ₦2,083,333 | 23% |
| Above ₦50,000,000 | Remaining | 25% |

### Deductions & Reliefs

- **Rent Relief**: 20% of annual rent, capped at ₦500,000
- **Pension**: Minimum 8% contribution (deductible)
- **NHF**: 2.5% contribution (deductible)
- **Threshold**: Income ≤ ₦800,000 annually pays zero tax

## 🔐 Environment Variables

See [.env.example](.env.example) for all required environment variables.

### Key Configuration Options

- `DATABASE_URL`: PostgreSQL connection string (e.g., `postgresql://user:pass@localhost:5432/dbname`)
- `REDIS_URL`: Redis connection string (e.g., `redis://:password@localhost:6379`)
- `SUPABASE_URL`: Supabase project URL (for production)
- `SUPABASE_KEY`: Supabase anonymous key (for production)
- `TWILIO_ACCOUNT_SID`: Twilio account identifier
- `TWILIO_AUTH_TOKEN`: Twilio authentication token
- `OPENAI_API_KEY`: OpenAI API key for GPT-4o-mini
- `PAYSTACK_SECRET_KEY`: Paystack secret key for payments

### Security Best Practices

⚠️ **NEVER commit:**
- `.env` files with real secrets
- API keys, passwords, or tokens in code
- Database credentials in config files

✅ **DO:**
- Use strong, unique passwords (min 32 characters)
- Generate passwords with `openssl rand -base64 32`
- Use environment variables for all secrets
- Change all default passwords before deployment
- Rotate credentials regularly

**Docker Security:**
The `docker-compose.dev.yml` uses environment variables with secure defaults:
```yaml
POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-changeme123}
```
This means: Use `POSTGRES_PASSWORD` from `.env` if set, otherwise use `changeme123` (which you MUST change!)

## 🗄️ Database Migrations

The project uses Alembic for database schema migrations.

### Common Migration Commands

```bash
# Create a new migration
pdm run makemigrations "description of changes"

# Apply migrations (upgrade to latest)
pdm run migrate

# Rollback last migration
pdm run downgrade

# View migration history
alembic history

# View current version
alembic current
```

### Migration Best Practices

- Always review auto-generated migrations before applying
- Test migrations on a copy of production data
- Write reversible migrations when possible
- Document complex migrations in the migration file

## 📚 Documentation

For detailed implementation guide, see [WhatsApp Tax Assistant.md](WhatsApp%20Tax%20Assistant.md)

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## 📄 License

MIT License - See LICENSE file for details

## ⚠️ Disclaimer

This bot provides tax estimates based on current Nigerian tax laws. It is intended for planning purposes and does not replace the advice of a certified tax professional.

## 📞 Support

For issues and questions, please open an issue on GitHub.

---

Built with ❤️ for Nigerian taxpayers

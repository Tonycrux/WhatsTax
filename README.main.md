# WhatsApp Tax Assistant

AI-powered WhatsApp bot for Nigerian tax compliance (NTA 2025)

## Project Status

🚧 **In Development** - Boilerplate setup complete

## Quick Links

- **Production Branch**: `main`
- **Development Branch**: `Dev`
- **Documentation**: See [README.md](README.md)

## Branch Strategy

This project uses **GitFlow**:
- `main` - Production releases only
- `Dev` - Active development
- `feature/*` - New features
- `release/*` - Release prep
- `hotfix/*` - Emergency fixes

## Getting Started

See [README.md](README.md) for complete setup instructions.

### For Development

```bash
git clone https://github.com/Tonycrux/WhatsTax-.git
cd WhatsTax
git checkout Dev
cp .env.example .env
pdm install -d
docker-compose -f docker-compose.dev.yml up
```

## Tech Stack

- FastAPI + Python 3.10+
- PostgreSQL + Alembic
- Redis
- OpenAI GPT-4o-mini
- Twilio WhatsApp API

---

Built with ❤️ for Nigerian taxpayers

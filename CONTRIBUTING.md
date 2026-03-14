# Contributing to WhatsApp Tax Assistant

Thank you for your interest in contributing to the WhatsApp Tax Assistant! This document provides guidelines for contributing to the project.

## GitFlow Branching Strategy

This project follows **GitFlow** branching model:

### Main Branches

- **`main`** - Production-ready code only
  - Stable, tested releases
  - Never commit directly to main
  - Merge only from `release/*` or `hotfix/*` branches
  
- **`Dev`** - Main development branch
  - Integration branch for features
  - Always deployable to staging
  - Base branch for all feature development

### Supporting Branches

- **`feature/*`** - New features
  - Branch from: `Dev`
  - Merge back to: `Dev`
  - Naming: `feature/tax-calculation`, `feature/whatsapp-webhook`
  
- **`release/*`** - Release preparation
  - Branch from: `Dev`
  - Merge to: `main` AND `Dev`
  - Naming: `release/v1.0.0`, `release/v1.1.0`
  - For version bumps, changelog, final testing
  
- **`hotfix/*`** - Emergency production fixes
  - Branch from: `main`
  - Merge to: `main` AND `Dev`
  - Naming: `hotfix/critical-tax-bug`, `hotfix/v1.0.1`

### Workflow Examples

#### Starting a new feature

```bash
# Make sure Dev is up to date
git checkout Dev
git pull origin Dev

# Create feature branch
git checkout -b feature/add-rent-relief
# Work on your feature...
git add .
git commit -m "feat: add rent relief calculation"

# Push and create PR to Dev
git push origin feature/add-rent-relief
```

#### Preparing a release

```bash
# Create release branch from Dev
git checkout Dev
git pull origin Dev
git checkout -b release/v1.0.0

# Update version in pyproject.toml, CHANGELOG, etc.
git commit -m "chore: bump version to 1.0.0"

# Merge to main
git checkout main
git merge --no-ff release/v1.0.0
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin main --tags

# Merge back to Dev
git checkout Dev
git merge --no-ff release/v1.0.0
git push origin Dev

# Delete release branch
git branch -d release/v1.0.0
```

#### Creating a hotfix

```bash
# Create hotfix from main
git checkout main
git pull origin main
git checkout -b hotfix/fix-tax-rounding

# Fix the issue
git commit -m "fix: correct tax rounding error"

# Merge to main
git checkout main
git merge --no-ff hotfix/fix-tax-rounding
git tag -a v1.0.1 -m "Hotfix version 1.0.1"
git push origin main --tags

# Merge to Dev
git checkout Dev
git merge --no-ff hotfix/fix-tax-rounding
git push origin Dev

# Delete hotfix branch
git branch -d hotfix/fix-tax-rounding
```

## Getting Started

### 1. Fork and clone the repository

```bash
git clone https://github.com/Tonycrux/WhatsTax-.git
cd WhatsTax
```

### 2. Checkout Dev branch

```bash
git checkout Dev
```

### 3. Install dependencies

```bash
pip install pdm
pdm install -d
```

### 4. Set up environment

```bash
cp .env.example .env
# Edit .env with test credentials
```

### 5. Create a feature branch from Dev

```bash
git checkout -b feature/your-feature-name
```

### Branch naming conventions (GitFlow)

- `feature/description` - New features (from Dev)
- `hotfix/description` - Emergency fixes (from main)
- `release/v1.0.0` - Release preparation (from Dev)
- `bugfix/description` - Non-critical bug fixes (from Dev)

## Code Standards

- **Style**: PEP 8 compliant
- **Line length**: 88 characters (Black default)
- **Type hints**: Use where possible
- **Docstrings**: Google-style for all public functions

## Before Submitting PR

```bash
# Format code
pdm run format

# Lint
pdm run lint

# Type check
pdm run type-check

# Run tests
pdm run test
```

## Commit Message Format

```
type: brief description

Examples:
feat: add rent relief calculation per NTA 2025
fix: correct tax band threshold for high earners
docs: update API endpoint documentation
test: add tests for tax calculator
refactor: extract tax logic to separate module
migration: add user profiles table
```

## Pull Request Process

### 1. Ensure your branch is up to date with Dev

```bash
git checkout Dev
git pull origin Dev
git checkout your-branch
git rebase Dev
```

### 2. Run all checks

Run format, lint, and tests

### 3. Push your branch

```bash
git push origin feature/your-feature-name
```

### 4. Create Pull Request

- Target: **`Dev`** branch (not main!)
- Fill out PR template with description and testing notes
- At least one maintainer review required
- All CI checks must pass
- Squash and merge into Dev

**Important:** 
- Feature PRs always target `Dev` branch
- Only release and hotfix branches merge to `main`
- Never commit directly to `main` or `Dev`

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive feedback
- Prioritize the community and project goals

---

Thank you for contributing to making tax compliance easier for Nigerians! 🇳🇬

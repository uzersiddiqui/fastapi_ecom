# Book CRUD Service

A professional FastAPI project scaffold for managing books with CRUD operations.

## Features

- FastAPI application with clean router/service/repository layers
- SQLAlchemy ORM and PostgreSQL-ready configuration
- Alembic migration support
- Environment configuration via `.env`
- Structured package layout for production readiness
- Example tests with `pytest` and `TestClient`

## Getting Started

1. Create a virtual environment

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

2. Install dependencies

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

3. Configure environment variables

Copy `.env.example` to `.env` and update values.

4. Run locally

```bash
uvicorn app.main:app --reload
```

## Environment Variables

- `DATABASE_URL` – SQLAlchemy connection URL
- `ENVIRONMENT` – application mode (`development`, `production`)
- `PROJECT_NAME` – API title

## Project Layout

- `app/` – application package
  - `api/` – routers and dependency wiring
  - `core/` – configuration and shared utilities
  - `db/` – database engine and base metadata
  - `models/` – SQLAlchemy entities
  - `repositories/` – database access abstractions
  - `schemas/` – Pydantic request/response models
  - `services/` – business logic layer
- `alembic/` – database migration tooling
- `tests/` – automated tests

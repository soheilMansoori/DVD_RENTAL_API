# DVD Rental API

A complete RESTful API for a DVD Rental system.

This project was built as a hands-on learning path to practice modern backend development with **FastAPI** and **SQLAlchemy** — from basic CRUD to authentication, relationships, testing, CI/CD, and Docker.

---

## Why this project?

I created this project to practice and connect the main concepts of building a real API:

- Designing a clean layered architecture (router → service → model)
- Working with relational data and foreign keys
- Implementing JWT authentication and role-based access
- Writing automated tests
- Setting up CI and running the app in Docker

It is an educational project, but structured like a production-ready API.

---

## What I learned

- Building APIs with **FastAPI**
- ORM modeling and relationships with **SQLAlchemy**
- Database migrations with **Alembic**
- Request/response validation with **Pydantic**
- JWT auth (access + refresh tokens) and password hashing
- Protecting routes (Public / Admin / Super Admin)
- Pagination, filtering, and nested endpoints
- Writing pytest tests with fixtures and auth clients
- GitHub Actions CI (Ruff + Pytest)
- Docker multi-stage builds and Docker Compose
- Seeding demo data safely

---

## Tech Stack

| Layer            | Technology                    |
| ---------------- | ----------------------------- |
| Framework        | FastAPI                       |
| ORM              | SQLAlchemy 2.x                |
| Database         | PostgreSQL                    |
| Migrations       | Alembic                       |
| Validation       | Pydantic v2                   |
| Auth             | python-jose, passlib (bcrypt) |
| Package manager  | uv                            |
| Linting / Format | Ruff                          |
| Tests            | Pytest, httpx                 |
| CI               | GitHub Actions                |
| Containers       | Docker, Docker Compose        |

---

## Project structure

```text
.
├── app/                  # Application package
│   ├── admin/
│   ├── actor/
│   ├── film/
│   ├── ...
│   └── core/
├── seeders/              # Database seed scripts
├── tests/                # Pytest suite
├── migrations/           # Alembic migrations
├── run.sh              # Run project
├── main.py               # App entrypoint
├── seeder.py             # Seed runner
├── Dockerfile
├── docker-compose.yml
├── API_ENDPOINTS.md      # Full endpoint reference
├── DATABASE_DIAGRAM.pdf      # Database diagram
└── pyproject.toml
```

---

## Features

- Full CRUD for all main entities
- Nested relationship endpoints (e.g. `/films/{id}/actors`)
- Pagination and filtering
- JWT authentication (access + refresh tokens)
- Admin / Super Admin route protection
- Delete protection when related data exists
- Health check endpoint
- Offline OpenAPI docs (fastapi-offline)
- Database seeders with Faker
- CI pipeline on `main` / `develop`

---

## Authentication

1. Login:

```http
POST /admins/login
Content-Type: application/json

{
  "username": "superadmin",
  "password": "your-password"
}
```

2. Use the access token:

```http
Authorization: Bearer <access_token>
```

3. Refresh token when needed:

```http
POST /admins/refresh
```

| Access level | Description             |
| ------------ | ----------------------- |
| Public       | No token required       |
| Admin        | Any active admin        |
| Super Admin  | `is_super_admin = true` |

---

## Run with Docker (recommended)

### Requirements

- Docker
- Docker Compose

### 1. Environment

Create a `.env` file (example):

```env
DB_URL=postgresql+psycopg://app_user:app_password@postgres:5432/dvdrental
ACCESS_TOKEN_SECRET_KEY=change-me-access-secret
REFRESH_TOKEN_SECRET_KEY=change-me-refresh-secret
FIRST_SUPER_ADMIN_EMAIL=admin@example.com
FIRST_SUPER_ADMIN_USERNAME=superadmin
FIRST_SUPER_ADMIN_PASSWORD=change-me-strong-password
```

> Inside Docker, the DB host must be the service name `postgres` (not `localhost`).

### 2. Build and start

```bash
docker compose up -d --build
```

This will:

- Start PostgreSQL
- Build the API image
- Run migrations (via entrypoint)
- Start the API on port `8000`

### 3. Check health

```bash
curl http://localhost:8000/health
```

### 4. Open docs

- Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
- ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

### 5. Useful commands

```bash
# logs
docker compose logs -f app

# stop
docker compose down

# stop + remove DB volume
docker compose down -v
```

---

## Run seeders

Seed demo data **after** the app/database is up:

```bash
docker compose exec app python seeder.py
```

Or locally (with venv and DB running):

```bash
uv run python seeder.py
```

Seeders create sample data for countries, cities, films, customers, rentals, payments, admins, and more.

> The first super admin can also be created automatically on app startup (lifespan), depending on your config.

---

## Run without Docker (local development)

### 1. Install dependencies

```bash
uv sync --all-groups
```

### 2. Configure `.env`

```env
DB_URL=postgresql+psycopg://app_user:app_password@localhost:5432/dvdrental
ACCESS_TOKEN_SECRET_KEY=dev-access-secret
REFRESH_TOKEN_SECRET_KEY=dev-refresh-secret
FIRST_SUPER_ADMIN_EMAIL=admin@example.com
FIRST_SUPER_ADMIN_USERNAME=superadmin
FIRST_SUPER_ADMIN_PASSWORD=superpass123
```

### 3. Start PostgreSQL

Use Docker only for DB if you want:

```bash
docker compose up -d postgres
```

### 4. Migrate

```bash
uv run alembic upgrade head
```

### 5. Run the app

```bash
uv run fastapi dev
```

or you can use uvicorn

```bash
uv run uvicorn main:app --reload
```

### 6. Run tests

```bash
uv run pytest
```

### 7. Lint / format

```bash
uv run ruff check .
uv run ruff format .
```

---

## API Endpoints

Full endpoint list with access levels:

📄 **[API_ENDPOINTS.md](./API_ENDPOINTS.md)**

### Quick overview

| Group            | Examples                                                    | Access                    |
| ---------------- | ----------------------------------------------------------- | ------------------------- |
| System           | `/`, `/health`                                              | Public                    |
| Auth             | `/admins/login`, `/admins/refresh`                          | Public                    |
| Admin profile    | `/admins/me`, `/admins/change-password`                     | Admin                     |
| Admin management | `/admins`, `/admins/{id}`                                   | Super Admin               |
| Catalog          | `/films`, `/actors`, `/categories`, `/languages`            | Public read / Admin write |
| Business         | `/customers`, `/rentals`, `/payments`, `/stores`, `/staffs` | Admin only                |

---

## Default demo admin (after seed / lifespan)

| Field    | Example value              |
| -------- | -------------------------- |
| Username | `superadmin`               |
| Password | value from `.env` / seeder |

Change default passwords before any real deployment.

---

## CI/CD

GitHub Actions runs on `main` and `develop`:

- Ruff lint
- Ruff format check
- Pytest

Workflow file: `.github/workflows/ci.yml`

---

## Author

**Soheil Mansoori**

Educational FastAPI project — DVD Rental API.

---

## License

This project is for learning and portfolio use.

# URL Shortener — Build Plan (v1)

## Goal
A minimal FastAPI + PostgreSQL URL shortener with link creation, redirects, and basic click tracking.

## Locked Stack
- Python, FastAPI, Uvicorn
- PostgreSQL 16 (Docker), SQLAlchemy, psycopg
- Pydantic, python-dotenv

## Locked v1 File Structure (Flat)
main.py, database.py, models.py, schemas.py,
docker-compose.yml, .env.example, requirements.txt

## Locked v1 Endpoints
- GET  /health               -> service check
- POST /shorten              -> create short code for a long URL
- GET  /{short_code}         -> HTTP redirect + increment clicks
- GET  /stats/{short_code}   -> click count and URL metadata

## Out of Scope for v1 (Do NOT add)
- Authentication / JWT / RBAC
- Custom aliases or link expiration
- Redis caching or rate limiting
- Alembic migrations (rely on create_all for v1)
- Dockerising FastAPI itself
- Frontend UI or extra nested folders

## Phases
- [x] Phase 1: Repo, .venv, .gitignore, Docker Postgres, /health
- [ ] Phase 2: database.py and models.py (urls table)
- [ ] Phase 3: schemas.py and core 3 endpoints in main.py
- [ ] Phase 4: Basic error handling, manual tests, update README

## Parking Lot (v2 Ideas)
- Custom aliases
- Link expiry timestamps
- Alembic migrations
- Rate limiting and pytest suite
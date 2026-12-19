# URL Shortener API

A lightweight backend URL shortener built with **Python**, **FastAPI**, and **PostgreSQL**. It generates short codes for long URLs, redirects incoming requests to the original target, and tracks basic click counts.

## Tech Stack
- **API Framework:** FastAPI + Uvicorn
- **Database:** PostgreSQL 16 (via Docker)
- **ORM & Driver:** SQLAlchemy + psycopg
- **Validation & Config:** Pydantic + python-dotenv

## Core Endpoints
- `POST /shorten` — Create a short code for a long URL
- `GET /{short_code}` — Redirect to the original URL and increment click count
- `GET /stats/{short_code}` — View basic link analytics
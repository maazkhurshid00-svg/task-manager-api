# Task Manager API

A REST API for managing personal tasks, built with FastAPI, SQLAlchemy, and JWT authentication. Each user can sign up, log in, and manage their own private list of tasks.

## Features

- User signup and login with hashed passwords (bcrypt)
- JWT-based authentication on all task endpoints
- Full CRUD for tasks (create, read, update, delete)
- Per-user data isolation — users can only see and modify their own tasks
- Auto-generated interactive API docs (Swagger UI)
- Test suite covering auth and task endpoints (pytest)

## Tech Stack

- **FastAPI** — web framework
- **SQLAlchemy** — ORM
- **SQLite** for local development (swappable to PostgreSQL via `DATABASE_URL`)
- **python-jose** — JWT handling
- **passlib + bcrypt** — password hashing
- **pytest + httpx** — testing

## Project Structure

app/

core/        # config, database session, security, auth dependency

models/      # SQLAlchemy models (User, Task)

schemas/     # Pydantic request/response schemas

routers/     # API route handlers (auth, tasks)

main.py      # app entrypoint

tests/         # pytest test suite

## Setup

1. Clone the repo and create a virtual environment:
python -m venv venv

venv\Scripts\activate

2. Install dependencies:
pip install -r requirements.txt

3. Run the server:
uvicorn app.main:app --reload

4. Open the interactive docs: http://127.0.0.1:8000/docs

## Running Tests
pytest -v

## API Overview

| Method | Endpoint          | Auth required | Description              |
|--------|-------------------|----------------|--------------------------|
| POST   | `/auth/signup`     | No             | Create a new user        |
| POST   | `/auth/login`      | No             | Get a JWT access token   |
| POST   | `/tasks/`          | Yes            | Create a task            |
| GET    | `/tasks/`          | Yes            | List your tasks          |
| GET    | `/tasks/{id}`      | Yes            | Get a single task        |
| PUT    | `/tasks/{id}`      | Yes            | Update a task            |
| DELETE | `/tasks/{id}`      | Yes            | Delete a task             |

Authenticated requests use the header: `Authorization: Bearer <access_token>`

## Roadmap

- [ ] Dockerize the app (API + Postgres)
- [ ] Add database migrations (Alembic)
- [ ] Add a background worker for async tasks
- [ ] CI pipeline (GitHub Actions) to run tests on every push
- [ ] Deploy to a live URL
# Bookly — FastAPI Beyond The CRUD

Learning repository following the **FastAPI Beyond The CRUD** playlist by Ssali Jonathan (`jod35`), building **Bookly**, an async REST API for a book review web service.

---

## Learning Progress

- [x] **Lecture 1:** Introduction, Setup & First FastAPI App (`/`, `/greet`)
- [x] **Lecture 2:** Path & Query Parameters, Request Headers (`/get_headers`)
- [x] **Lecture 3:** In-Memory CRUD REST API (`GET`, `POST`, `PATCH`, `DELETE`), Pydantic Models (`Book`, `BookUpdateModel`), `response_model`, HTTP Status Codes, `HTTPException`
- [x] **Lecture 4:** Modular Project Structure with `APIRouter` (`src/` layout, `books` package, `schemas.py`, `book_data.py`, `routes.py`, `include_router`, API versioning `/api/v1/books`)
- [x] **Lecture 5:** Databases with SQLModel & Async PostgreSQL (`bookly_db`, `.env`, `src/config.py`, `src/db/main.py`, `lifespan`, `src/books/models.py`)
- [ ] **Lecture 6:** CRUD with Async SQLModel & Dependency Injection (`service.py`, `get_session`) — *Up Next*

---

## Tech Stack

- **Framework:** FastAPI (`v1` API at `/api/v1/books`)
- **ORM / Models:** SQLModel + SQLAlchemy (Async)
- **Database:** PostgreSQL (`asyncpg`)
- **Config:** `pydantic-settings` (`.env`)
- **Package Manager:** `uv` (Python 3.12)

---

## Project Structure

```text
.
├── main.py                  # Original single-file app (Lectures 1–3)
├── progress.md              # Detailed session-by-session learning log
└── src/
    ├── __init__.py          # FastAPI app entry point & lifespan
    ├── config.py            # Environment settings (DATABASE_URL)
    ├── db/
    │   └── main.py          # Async engine & init_db()
    └── books/
        ├── book_data.py     # In-memory sample book list
        ├── models.py        # SQLModel Book table
        ├── routes.py        # APIRouter CRUD endpoints
        └── schemas.py       # Pydantic request/response schemas
```

---

## Running Locally

1. **Create `.env`** with your PostgreSQL connection string:
   ```env
   DATABASE_URL=postgresql+asyncpg://<user>:<password>@localhost:5432/bookly_db
   ```
2. **Start PostgreSQL** and ensure `bookly_db` exists.
3. **Run the development server:**
   ```bash
   uv run fastapi dev src/
   ```
4. Open Swagger UI at `http://127.0.0.1:8000/docs`.

# FastAPI Beyond The CRUD — Learning Progress

> **How to resume:** Whenever a new session starts, read this file first to see where Sujit is in the playlist, what code exists in the workspace, and what was covered last.

---

## Course Info
- **Playlist:** FastAPI Beyond The CRUD (by Ssali Jonathan / `jod35`)
- **Workspace:** `/home/sujitkr268/github/FastApi`
- **Current Video:** Lecture 6 — *CRUD with Async SQLModel & Dependency Injection (`service.py`, `get_session`)*

---

## Progress Tracker

- [x] **Lecture 1:** Introduction, Setup & First FastAPI App (`/`, `/greet`)
- [x] **Lecture 2:** Path & Query Parameters, Request Headers (`/get_headers`)
- [x] **Lecture 3:** In-Memory CRUD REST API (`GET`, `POST`, `PATCH`, `DELETE`), Pydantic Models (`Book`, `BookUpdateModel`), `response_model`, HTTP Status Codes, `HTTPException`
- [x] **Lecture 4:** Modular Project Structure with `APIRouter` (`src/` layout, `books` package, `schemas.py`, `book_data.py`, `routes.py`, `include_router`, API versioning `/api/v1/books`)
- [x] **Lecture 5:** Databases with SQLModel & Async PostgreSQL (`bookly_db`, `.env`, `src/config.py`, `src/db/main.py`, `lifespan`, `src/books/models.py`)
- [ ] **Lecture 6:** CRUD with Async SQLModel & Dependency Injection (`service.py`, `get_session`)

---

## Current Codebase Snapshot
- `src/__init__.py`: FastAPI app entry point (`version = "v1"`, `app = FastAPI(...)`, mounts `book_router` at `/api/v1/books` with `tags=["books"]`)
- `src/books/__init__.py`: Package marker
- `src/books/book_data.py`: In-memory `books` list (6 books)
- `src/books/schemas.py`: Pydantic models `Book` and `BookUpdateModel`
- `src/books/routes.py`: `book_router = APIRouter()` with all 5 CRUD endpoints (`GET /`, `POST /`, `GET /{book_id}`, `PATCH /{book_id}`, `DELETE /{book_id}`)
- `main.py` (157 lines): Original single-file Lecture 1–3 implementation (kept for reference)

---

## Session Log

### Session 1 — 2026-12-24
- **Starting Point:** Completed Lecture 3 in `main.py`.
- **What We Covered:**
  - Created `progress.md` to persist learning progress and session notes across conversations.
  - Taught **Lecture 4 (Modular Project Structure & `APIRouter`)** from the creator's perspective, mapped directly onto Sujit's existing `main.py`:
    1. **Why refactor** out of a single `main.py` before adding databases, auth, and users.
    2. **Target folder structure** (`src/__init__.py`, `src/books/__init__.py`, `src/books/book_data.py`, `src/books/schemas.py`, `src/books/routes.py`, and `src/__init__.py` as the app entry point).
    3. **Separating concerns:** Data (`book_data.py`), Pydantic validation (`schemas.py`), and HTTP endpoints (`routes.py` using `APIRouter`).
    4. **Registering routers & API versioning:** Using `app.include_router(book_router, prefix=f"/api/{version}/books", tags=["books"])`.
    5. **Running the refactored app:** `fastapi dev src/` (instead of `fastapi dev main.py`), and key gotchas (relative vs `src.` imports, trailing slashes, Swagger UI tags).
- **Next Action:**
  1. Watch Video 4 with the "First Principles" lens (don't just copy-paste; pause & predict each file before I write it in the video).
  2. Refactor `main.py` into `src/` (`src/__init__.py`, `src/books/__init__.py`, `book_data.py`, `schemas.py`, `routes.py`).
  3. Run `fastapi dev src/` and test every endpoint in `/docs` (`/api/v1/books/`).
  4. Come back to review the refactor + do a quick mentor check before moving to Lecture 5.
- **Follow-up (Same Session):** Connected Lecture 4 (`APIRouter`, `schemas.py`, `src/` layout, `/api/v1/books`) to **Backend from First Principles (Sriniously)** concepts—routing/dispatching, separation of concerns, boundary contracts, API evolution, and team/codebase scalability—using real-life examples. Gave Sujit the mentor action plan for Video 4.

### Session 2 — 2026-12-25
- **What We Covered:**
  - Installed `sqlmodel`, `asyncpg`, `pydantic-settings`, and `greenlet` in `.venv`.
  - Set up local PostgreSQL database `bookly_db` and verified TCP connection on `localhost:5432`.
  - Created `.env`, `.gitignore`, `src/config.py` (`Settings(BaseSettings)`), `src/db/main.py` (`async_engine` + `init_db()`), and wired `life_span` into `src/__init__.py`.
  - Removed unused `src/books/config.py`, created `src/books/models.py` (`Book` SQLModel table with `UUID` primary key and timestamps), and verified `public.books` table creation in `bookly_db`.
  - Fixed imports and syntax in `src/db/main.py`, initialized Git repository, added `README.md`, and pushed to GitHub (`sujitkr268/FastApi`).
- **Next Action:**
  - Move to **Lecture 6**: add `get_session()` in `src/db/main.py`, create `src/books/service.py`, update `src/books/schemas.py`, and connect `src/books/routes.py` to PostgreSQL.

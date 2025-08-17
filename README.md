# LawVriksh – Backend Intern Credits (Assignment 2)

A FastAPI service to track user credits with daily automated increments and a safe external schema update API.

## Features
- Users & Credits SQL schema (`schema.sql`)
- Endpoints:
  - `GET /api/credits/{user_id}`
  - `POST /api/credits/{user_id}/add` (body: `{ "amount": number }`)
  - `POST /api/credits/{user_id}/deduct` (no negative balances)
  - `PATCH /api/credits/{user_id}/reset`
  - `POST /api/schema/update` (safe DDL allowlist)
- Background job: **+5 credits to all users daily at 00:00 UTC** (APScheduler)
- Postman collection: `postman_collection.json`
- Optional helper: `POST /api/users` to create a user for testing

## Quick Start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
# Default uses SQLite file ./credits.db. For Postgres/MySQL, edit DATABASE_URL.

uvicorn src.main:app --reload
```

- Open Swagger UI: http://127.0.0.1:8000/docs

## Database

- `schema.sql` is compatible with PostgreSQL/MySQL.
- The app can run with SQLite (`DATABASE_URL=sqlite:///./credits.db`) for local dev.

## Postman Collection

Import `postman_collection.json` and run:
1. Create a user:
   - `POST /api/users`
   ```json
   { "user_id": 1, "email": "a@b.com", "name": "User" }
   ```
2. Get credits: `GET /api/credits/1`
3. Add credits: `POST /api/credits/1/add` `{ "amount": 50 }`
4. Deduct credits: `POST /api/credits/1/deduct` `{ "amount": 20 }`
5. Reset credits: `PATCH /api/credits/1/reset`
6. Schema update (example):
   - `POST /api/schema/update`  
     Body:
     ```json
     { "ddl": "ALTER TABLE credits ADD COLUMN IF NOT EXISTS source VARCHAR(64)" }
     ```

## Background Job

- Runs daily at **00:00 UTC**, adding **5** credits to all users and updating `last_updated`.
- APScheduler starts automatically on app startup.
# Class Project — Notes & Groups Service

A Python class project implementing a small notes-and-groups service with a clean layered architecture: ORM models, CRUD repositories, and a service layer on top of PostgreSQL.

## Tech stack

- **Python** with **SQLAlchemy 2.0** (ORM)
- **PostgreSQL** via `psycopg`
- **Alembic** for database migrations
- **python-dotenv** for environment configuration
- **Docker Compose** (`compose.yaml`) for the database

## Project structure

```
app/
├── crud/                 # Data-access layer
│   ├── group_crud.py
│   └── note_crud.py
└── service1/             # Domain + service layer
    ├── models.py         # Note and Group ORM models
    ├── database.py       # Engine / session setup (DATABASE_URL)
    ├── note_service.py   # Note business logic
    ├── group_service.py  # Group business logic
    ├── storage.py
    └── main.py           # Composition root + smoke example
migrations/               # Alembic migrations
```

## How to run

1. Start the database:

   ```bash
   docker compose up -d
   ```

2. Create a `.env` file based on `.env.example` and set `DATABASE_URL`.

3. Install dependencies and run migrations:

   ```bash
   pip install -r requirements.txt
   alembic upgrade head
   ```

4. Run the smoke example (as a module, because of relative imports):

   ```bash
   python -m app.service1.main
   ```

## What I practiced

- Layered architecture: models → CRUD → services
- SQLAlchemy ORM modeling and relationships
- Alembic migration workflow
- Environment-based configuration with `.env`

---

By [Hasti (@hcteai)](https://github.com/hcteai) 💙

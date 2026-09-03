# FastAPI Task Manager API

A production-ready RESTful API service for managing tasks and categories. Built with FastAPI, PostgreSQL, SQLAlchemy 2.0 (ORM), and Pydantic v2.

## Tech Stack

* **Language:** Python 3.12+
* **Framework:** FastAPI
* **Database:** PostgreSQL
* **ORM:** SQLAlchemy 2.0 (Async/Sync Session Management)
* **Data Validation:** Pydantic v2
* **Containerization:** Docker
* **ASGI Server:** Uvicorn

## Features

* **Task Management:** Full CRUD operations, task status filtering, and partial updates (`PATCH`).
* **Category Management:** Categorization for task organization with dedicated endpoints.
* **API Documentation:** Auto-generated interactive documentation via Swagger UI and ReDoc.
* **CORS Support:** Configured cross-origin resource sharing for frontend integration.

## Project Structure

```text
app/
├── api/
│   ├── routers/
│   │   ├── categories.py
│   │   ├── tasks.py
│   │   └── router.py
│   ├── dependencies.py
│   └── router.py
├── core/
│   └── config.py
├── db/
│   ├── base.py
│   └── session.py
├── models/
│   ├── category.py
│   └── task.py
├── schemas/
│   ├── category.py
│   └── task.py
└── main.py



```
# 1. Run database
docker run -d --name task_postgres -p 15432:5432 -e POSTGRES_PASSWORD=admin postgres

# 2. Install dependencies & run app
pip install -r requirements.txt
uvicorn main:app --reload --port 8080
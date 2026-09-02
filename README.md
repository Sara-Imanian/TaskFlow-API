# TaskFlow-API

A simple **Task Management REST API** built with **FastAPI**.

This project was created to practice building APIs, handling HTTP requests, implementing CRUD operations, validation, error handling, and connecting an API to a SQLite database.

---

## About

This project provides a simple Task Management API with the following operations:

- Create a new task
- Get the list of tasks
- Get a specific task
- Update a task
- Delete a task
- Mark a task as completed

The application also includes a simple frontend that communicates with the FastAPI backend using **JavaScript Fetch API and JSON**.

Tasks are stored in a **SQLite database** using **SQLModel**.

---

## Technologies

- **Python**
- **FastAPI**
- **Uvicorn**
- **SQLModel**
- **SQLite**
- **Pydantic**
- **HTML**
- **CSS**
- **JavaScript**
- **Fetch API**
- **JSON**

---

## CRUD Operations

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/tasks` | Create a new task |
| `GET` | `/tasks` | Get all tasks |
| `GET` | `/tasks/{task_id}` | Get a specific task |
| `PATCH` | `/tasks/{task_id}` | Update a task |
| `DELETE` | `/tasks/{task_id}` | Delete a task |

---

## Run the Project

Install the dependencies:

    pip install -r requirements.txt

Run the server:

    python -m uvicorn app:app --reload

The application will be available at:

    http://127.0.0.1:8000

---

## API Documentation

FastAPI automatically provides interactive API documentation.

### Swagger UI

    http://127.0.0.1:8000/docs
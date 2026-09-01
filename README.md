# TaskFlow-API

A simple **Todo List REST API** built with **FastAPI**.

This is my first FastAPI project, created to practice building APIs, handling HTTP requests, and implementing basic CRUD operations.

---

## About

This project provides a simple Todo List API with the following operations:

- Create a new todo
- Get the list of todos
- Update a todo
- Delete a todo
- Mark a todo as completed

The todos are stored in an **in-memory list**, so the data is reset whenever the application restarts.

---

## Technologies

- **Python**
- **FastAPI**
- **Uvicorn**
- **Pydantic**
- In-memory list

---

## CRUD Operations

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/todos` | Create a new todo |
| `GET` | `/todos` | Get all todos |
| `GET` | `/todos/{id}` | Get a specific todo |
| `PUT` | `/todos/{id}` | Update a todo |
| `DELETE` | `/todos/{id}` | Delete a todo |

---

## Run the Project

Install the dependencies:

    pip install -r requirements.txt

Run the server:

    uvicorn app:app --reload

The API will be available at:

    http://127.0.0.1:8000

---

## API Documentation

FastAPI automatically provides interactive API documentation.

### Swagger UI

    http://127.0.0.1:8000/docs

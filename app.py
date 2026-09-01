from datetime import datetime
from typing import Optional

from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from sqlmodel import (
    SQLModel,
    Field,
    Session,
    create_engine,
    select
)


# =========================
# DATABASE MODELS
# =========================

class Task(SQLModel, table=True):

    id: Optional[int] = Field(
        default=None,
        primary_key=True
    )

    title: str = Field(
        min_length=1,
        max_length=200
    )

    description: Optional[str] = Field(
        default=None,
        max_length=500
    )

    completed: bool = Field(
        default=False
    )

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )


class TaskCreate(SQLModel):

    title: str = Field(
        min_length=1,
        max_length=200
    )

    description: Optional[str] = Field(
        default=None,
        max_length=500
    )


class TaskUpdate(SQLModel):

    title: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=200
    )

    description: Optional[str] = Field(
        default=None,
        max_length=500
    )

    completed: Optional[bool] = None


# =========================
# APP + DATABASE
# =========================

app = FastAPI(
    title="Todo List API",
    description="A simple Todo List REST API",
    version="1.0.0"
)

engine = create_engine(
    "sqlite:///./todos.db",
    echo=True
)


# =========================
# FRONTEND
# =========================

templates = Jinja2Templates(
    directory="templates"
)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

# =========================
# STARTUP
# =========================

@app.on_event("startup")
def on_startup():

    SQLModel.metadata.create_all(engine)


# =========================
# DATABASE SESSION
# =========================

def get_session():

    with Session(engine) as session:
        yield session


# =========================
# GLOBAL ERROR HANDLER
# =========================

@app.exception_handler(Exception)
async def general_exception_handler(
    request: Request,
    exc: Exception
):

    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error"
        }
    )


# =========================
# CREATE TASK
# =========================

@app.post(
    "/tasks",
    response_model=Task,
    status_code=201
)
def create_task(
    payload: TaskCreate,
    session: Session = Depends(get_session)
):

    task = Task.model_validate(payload)

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


# =========================
# GET ALL TASKS
# =========================

@app.get(
    "/tasks",
    response_model=list[Task]
)
def list_tasks(
    session: Session = Depends(get_session)
):

    statement = select(Task).order_by(
        Task.created_at.desc()
    )

    tasks = session.exec(statement).all()

    return tasks


# =========================
# GET ONE TASK
# =========================

@app.get(
    "/tasks/{task_id}",
    response_model=Task
)
def get_task(
    task_id: int,
    session: Session = Depends(get_session)
):

    task = session.get(Task, task_id)

    if not task:

        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


# =========================
# UPDATE TASK
# =========================

@app.patch(
    "/tasks/{task_id}",
    response_model=Task
)
def update_task(
    task_id: int,
    payload: TaskUpdate,
    session: Session = Depends(get_session)
):

    task = session.get(Task, task_id)

    if not task:

        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    updates = payload.model_dump(
        exclude_unset=True
    )

    for key, value in updates.items():

        setattr(
            task,
            key,
            value
        )

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


# =========================
# DELETE TASK
# =========================

@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    session: Session = Depends(get_session)
):

    task = session.get(Task, task_id)

    if not task:

        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    session.delete(task)
    session.commit()

    return {
        "message": "Task deleted successfully"
    }
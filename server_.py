from fastapi import FastAPI, HTTPException, status, Request
from pydantic import BaseModel, Field
from fastapi.responses import JSONResponse
from datetime import datetime
from typing import Dict, List

print("SERVER_ LOADED FROM:", __file__)

app = FastAPI(
    title="Task Service API",
    description="Сервис управления задачами",
    version="1.0.0"
)


# Модели данных

class TaskCreate(BaseModel):
    name: str = Field(..., min_length=1, description="Название задачи")

class Task(BaseModel):
    id: int
    name: str
    completed: bool = False

class TaskUpdate(BaseModel):
    name: str
    completed: bool

# Хранилище в памяти

tasks: Dict[int, Task] = {}
task_id_sequence: int = 1

# Стандартизация ошибок
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    error_code = "INTERNAL_ERROR"

    if exc.status_code == 404:
        error_code = "TASK_NOT_FOUND"
    elif exc.status_code == 400:
        error_code = "BAD_REQUEST"
    elif exc.status_code == 422:
        error_code = "VALIDATION_ERROR"

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "errorCode": error_code,
            "message": exc.detail,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
    )

# Эндпоинты

@app.post(
    "/api/v1/tasks",
    response_model=Task,
    status_code=status.HTTP_201_CREATED
)
def create_task(task_data: TaskCreate):
    """
    Создание новой задачи
    """
    global task_id_sequence

    task = Task(
        id=task_id_sequence,
        name=task_data.name,
        completed=False
    )

    tasks[task_id_sequence] = task
    task_id_sequence += 1

    return task

@app.get(
    "/api/v1/tasks/{task_id}",
    response_model=Task
)
def get_task(task_id: int):
    """
    Получение задачи по id
    """
    task = tasks.get(task_id)

    if not task:
        raise HTTPException(
            status_code=404,
        )

    return task

@app.put(
    "/api/v1/tasks/{task_id}",
    response_model=Task
)
def update_task(task_id: int, task_data: TaskUpdate):
    """
    Обновление задачи по id
    """
    print("PUT HANDLER CALLED")
    task = tasks.get(task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail=f"Task with id {task_id} was not found"
        )

    updated_task = Task(
        id=task_id,
        name=task_data.name,
        completed=task_data.completed
    )

    tasks[task_id] = updated_task
    return updated_task

@app.get(
    "/api/v1/tasks",
    response_model=List[Task]
)
def get_all_tasks():
    """
    Получение списка всех задач
    """
    return list(tasks.values())
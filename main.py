from fastapi import FastAPI, status
from pydantic import BaseModel
from uuid import uuid4
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
)

tasks: list[TaskChema] = []

categories: list[CategoryChema] = []

class TaskChema(BaseModel):
    id: str
    title: str
    completed: bool

class TaskCreateChema(BaseModel):
    title: str

class TaskUpdateChema(BaseModel):
    title: str | None = None # Это если значение не обязательно, чтобы не было ошибки 
    completed: bool | None = None

class CategoryChema(BaseModel):
    id: str
    name: str

class CategoryCreateChema(BaseModel):
    name: str

class CategoryUpdateSchema(BaseModel):
    name: str | None = None

    
@app.get('/tasks')
def read_tasks() -> list[TaskChema]:
    return tasks 

@app.get('/categories')
def read_categories() -> list[CategoryChema]:
    return categories


@app.post('/tasks', status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreateChema) -> TaskChema:
    new_task = TaskChema(id=str(uuid4()), title=payload.title, completed=False)

    tasks.append(new_task)
    return new_task

@app.post('/categories', status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoryCreateChema) -> CategoryChema:
    new_category = CategoryChema(id=str(uuid4()), name=payload.name)

    categories.append(new_category)
    return new_category



@app.patch('/tasks/{task_id}')
def update_task(task_id: str, payload: TaskUpdateChema):
    for task in tasks: 
        if task_id == task_id:
            if payload.title:
                task.title = payload.title
            if payload.completed is not None:
                task.completed = payload.completed
            
            return task

@app.patch('/categories/{category_id}', status_code=status.HTTP_404_NOT_FOUND)
def update_category(category_id: str, payload: CategoryUpdateSchema):
    for category in categories:
        if category.id == category_id:
            if payload.name is not None:
                category.name = payload.name

            return category


@app.delete('/tasks/{task_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id):
    for task in tasks:
        if task_id == task_id:
            tasks.remove(task)

@app.delete('/categories/{category_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id):
    for category in categories:
        if category_id == category.id:
            categories.remove(category)


            
import os
import django
from typing import Union
from asgiref.sync import sync_to_async

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()
from fastapi import FastAPI
from app1.models import Todo

app = FastAPI()

items = []


@app.get("/{name}")
def read_root(name: str) -> Union[str, dict]:
    return {"Hello": name}


@app.get("/todos/")
async def get_todos():
    todos = await sync_to_async(list)(Todo.objects.all())
    return [{"id": todo.pk, "task": todo.task, "is_done": todo.is_done} for todo in todos]

@app.post("/todos/")
async def create_todo(task: str):
    new_todo = Todo(task=task)
    await sync_to_async(new_todo.save)()
    return {"id": new_todo.pk, "task": new_todo.task, "is_done": new_todo.is_done}
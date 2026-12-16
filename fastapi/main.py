from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
from pathlib import Path

DB_FILE = Path("tasks.json")

def load_tasks():
    if DB_FILE.exists():
        return json.loads(DB_FILE.read_text())
    return {}

def save_tasks(tasks):
    DB_FILE.write_text(json.dumps(tasks, indent=2))

app = FastAPI()

class Task(BaseModel):
    title: str
    done: bool = False

@app.get("/")
def read_root():
    return {"message": "Hello World!"}

@app.post("/tasks")
def create_task(task: Task):
    tasks = load_tasks()
    max_task_id = [int(k) for k in tasks]
    new_taskid = str(max(max_task_id, default=0) + 1)
    tasks[new_taskid] = task.model_dump()
    save_tasks(tasks)
    return {"id": new_taskid, **tasks[new_taskid]}

@app.get("/tasks")
def list_tasks():
    return load_tasks()

@app.put("/tasks/{task_id}")
def update_task(task_id: str, task: Task):
    tasks = load_tasks()
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    tasks[task_id] = task.model_dump()
    save_tasks(tasks)
    return {"id": task_id, **tasks[task_id]}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: str):
    tasks = load_tasks()
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    deleted = tasks.pop(task_id)
    save_tasks(tasks)
    return {"id": task_id, **deleted}


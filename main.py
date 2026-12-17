
from fastapi import FastAPI, Response
from pydantic import BaseModel
from typing import Literal

app = FastAPI()

# MODEL
class Task(BaseModel):
    task_id: int = 0
    title: str
    description: str
    status: Literal["pending", "in_progress", "completed"]


# DATABASE
tasks = []
Id = 0


# CREATE TASK
@app.post("/tasks/")
def create_task(task: Task, response: Response):
    global Id

    Id += 1
    task.task_id = Id

    tasks.append(task)

    response.status_code = 201

    return {
        "message": "Task created successfully",
        "task": task,
        "isSuccess": True
    }


# GET ALL TASKS
@app.get("/tasks/")
def get_tasks(response: Response):

    response.status_code = 200

    return {
        "message": "Tasks fetched successfully",
        "tasks": tasks,
        "isSuccess": True
    }


# GET TASK BY ID
@app.get("/tasks/{taskid}")
def get_task_by_id(taskid: int, response: Response):

    for t in tasks:
        if t.task_id == taskid:

            response.status_code = 200

            return {
                "task": t,
                "isSuccess": True
            }

    response.status_code = 404

    return {
        "message": "Task not found",
        "isSuccess": False
    }


# UPDATE TASK
@app.put("/tasks/{taskid}")
def update_task(taskid: int, task: Task, response: Response):

    for index, old_task in enumerate(tasks):

        if old_task.task_id == taskid:

            task.task_id = taskid
            tasks[index] = task

            response.status_code = 200

            return {
                "message": "Task updated successfully",
                "task": task,
                "isSuccess": True
            }

    response.status_code = 404

    return {
        "message": "Task not found",
        "isSuccess": False
    }




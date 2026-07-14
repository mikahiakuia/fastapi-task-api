from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel

app = FastAPI(
    title="Task API",
    version="1.0",
    description="A simple API for creating, reading, updating, and deleting tasks."
)


tasks = [
    {"id": 1, "title": "Learn Python", "done": False},
    {"id": 2, "title": "Build an API", "done": False},
    {"id": 3, "title": "Practice Git", "done": True}
]


class NewTask(BaseModel):
    title: str


class UpdateTask(BaseModel):
    title: str | None = None
    done: bool | None = None


@app.get("/", summary="Show API information")
def home():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }


@app.get("/health", summary="Check if the server is running")
def health():
    return {"status": "ok"}


@app.get("/tasks", summary="List all tasks")
def get_tasks():
    return tasks


@app.get("/tasks/{task_id}", summary="Get one task")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )


@app.post("/tasks", status_code=201, summary="Create a new task")
def create_task(new_task: NewTask):
    if not new_task.title.strip():
        raise HTTPException(
            status_code=400,
            detail="Title cannot be empty"
        )

    new_id = max(task["id"] for task in tasks) + 1

    task = {
        "id": new_id,
        "title": new_task.title,
        "done": False
    }

    tasks.append(task)

    return task


@app.put("/tasks/{task_id}", summary="Update a task")
def update_task(task_id: int, updates: UpdateTask):
    for task in tasks:
        if task["id"] == task_id:
            if updates.title is None and updates.done is None:
                raise HTTPException(
                    status_code=400,
                    detail="Provide a title or done value"
                )

            if updates.title is not None:
                if not updates.title.strip():
                    raise HTTPException(
                        status_code=400,
                        detail="Title cannot be empty"
                    )

                task["title"] = updates.title

            if updates.done is not None:
                task["done"] = updates.done

            return task

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )


@app.delete(
    "/tasks/{task_id}",
    status_code=204,
    summary="Delete a task"
)
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return Response(status_code=204)

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )
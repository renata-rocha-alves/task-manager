from fastapi import FastAPI
from task import TaskModel, TaskResponseModel
from taskSDK import get_tasks, create_task, get_task_by_id, update_task_by_id, delete_task_by_id

app = FastAPI()

# GET routes
@app.get("/", response_model=list[TaskResponseModel])
async def root(skip: int = 0, limit: int = 100):
    """Returns a list of tasks, throws an exception if there's an error."""
    return get_tasks(skip, limit)

@app.get("/task/{task_id}", response_model=TaskResponseModel)
def get_task(task_id: int):
    "Returns a task with the specified ID"
    return get_task_by_id(task_id)

# POST route
@app.post("/task")
def add_task(task: TaskModel):
    "Creates a new task"
    create_task(task)

    return { "message": "Task created successfully."}

# PUT route
@app.put("/task/{task_id}")
def update_task(task_id: int, task: TaskModel):
    "Updates a task with the specified ID"
    update_task_by_id(task_id, task)

    return { "message": "Task updated successfully."}

# DELETE route
@app.delete("/task/{task_id}")
def delete_task(task_id: int):
    "Deletes a task with the specified ID"
    delete_task_by_id(task_id)

    return { "message": "Task deleted successfully."}

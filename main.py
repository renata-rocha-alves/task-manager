from fastapi import FastAPI
from task import TaskModel, TaskResponseModel
from taskSDK import get_tasks, create_task

app = FastAPI()

# GET routes
@app.get("/", response_model=list[TaskResponseModel])
async def root(skip: int = 0, limit: int = 100):
    """Returns a list of tasks, throws an exception if there's an error."""
    return get_tasks(skip, limit)

# POST routes
@app.post("/task")
def add_task(task: TaskModel):
    "Creates a new task"
    create_task(task)

    return { "message": "Task created successfully."}

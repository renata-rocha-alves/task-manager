import datetime
from fastapi import HTTPException, status
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import SQLAlchemyError

from task import Task, TaskModel, Base

# creates a DB file and connects to it
engine = create_engine('sqlite:///tasks.db', echo=True)

# takes all the classes that inherit from Base and creates the tables in the DB used by the engine
Base.metadata.create_all(bind=engine)
# class to create sessions with the specified engine
Session = sessionmaker(bind=engine)
# instance of the session class
session = Session()

def create_task(new_task: TaskModel):
    """Creates a new task and adds it to the table."""
    try:
        # gets the data from the Pydantic model and creates a new Task (SQLAlchemy) object
        new_task = Task(**new_task.model_dump())
        session.add(new_task)
        session.commit()
    except SQLAlchemyError as e:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while creating the task: {e}"
        )
    else:
        return new_task

def get_task_by_id(task_id: int):
    """Returns a task with the specified ID."""
    try:
        # one_or_none() returns None if the task is not found, instead of raising an exception
        task = session.query(Task).filter(Task.id == task_id).one_or_none()
        if task is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Task with ID {task_id} not found."
            )
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while retrieving the task: {e}"
        )
    else:
        return task

def get_tasks(skip: int = 0, limit: int = 100):
    """Returns all tasks in the table."""
    try:
        # offset and limit create the pagination when getting data from the table
        tasks = session.query(Task).offset(skip).limit(limit).all()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while retrieving tasks: {e}"
        )
    else:
        return tasks

def update_task_by_id(task_id: int, new_task: TaskModel):
    """Updates a task with the specified ID."""
    try:
        task = session.query(Task).filter(Task.id == task_id).one_or_none()
        if task is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Task with ID {task_id} not found."
            )

        new_task = Task(**new_task.model_dump())
        task.title = new_task.title
        task.description = new_task.description
        task.status = new_task.status

        session.commit()
    except SQLAlchemyError as e:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while updating the task: {e}"
        )

def delete_task_by_id(task_id: int):
    """Deletes a task with the specified ID."""
    try:
        task = session.query(Task).filter(Task.id == task_id).one_or_none()
        if task is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Task with ID {task_id} not found."
            )

        session.delete(task)
        session.commit()
    except SQLAlchemyError as e:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while deleting the task: {e}"
        )
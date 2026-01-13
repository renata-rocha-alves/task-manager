import datetime
from pydantic import BaseModel, ConfigDict
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base

# SQLAlchemy base class to be extended by the models
Base = declarative_base()

# Pydantic base to validate the API requests
class TaskModel(BaseModel):
    title: str
    description: str | None = None
    status: str = 'to be done'

# pydantic model to be used in the API responses
class TaskResponseModel(TaskModel):
    id: int
    created_at: datetime.datetime

    # allows Pydantic to read data from SQLAlchemy objects
    model_config = ConfigDict(from_attributes=True)

class Task(Base):
    # name of the table in the DB for this class, usually plural
    __tablename__ = 'tasks'

    # columns of the table
    id = Column('id', Integer, primary_key=True)
    title = Column('title', String)
    description = Column('description', String)
    status = Column('status', String)
    created_at = Column('created_at', DateTime)

    # constructor receives the columns to be used as attributes
    def __init__(self, title, description, status):
        self.title = title
        self.description = description
        self.status = status
        self.created_at = datetime.datetime.now()

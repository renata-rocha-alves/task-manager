import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import declarative_base

# SQLAlchemy base class to be extended by the models
Base = declarative_base()

class Task(Base):
    # name of the table in the DB for this class, usually plural
    __tablename__ = 'tasks'

    # columns of the table
    t_id = Column('id', Integer, primary_key=True)
    title = Column('title', String)
    description = Column('description', String)
    status = Column('status', Boolean)
    created_at = Column('created_at', DateTime)

    # constructor receives the columns to be used as attributes
    def __init__(self, t_id, title, description, status, created_at):
        self.t_id = t_id
        self.title = title
        self.description = description
        self.status = status
        self.created_at = created_at

    def __repr__(self):
        """Return a human-readable representation of the model instance."""
        return f'<Task {self.t_id}: {self.title} - {self.description} - {self.created_at} - {self.status}>'
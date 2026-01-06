import datetime
from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base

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

# creates a DB file and connects to it
engine = create_engine('sqlite:///tasks.db', echo=True)

# takes all the classes that inherit from Base and creates the tables in the DB used by the engine
Base.metadata.create_all(bind=engine)

# class to create sessions with the specified engine
Session = sessionmaker(bind=engine)
# instance of the session class
session = Session()

# creates task objects, adds them to the session and commit to apply the changes
task1 = Task(1, 'Task 1', 'Task 1 description', True, datetime.datetime.now())
task2 = Task(2, 'Task 2', 'Task 2 description', False, datetime.datetime.now())
task3 = Task(3, 'Task 3', 'Task 3 description', True, datetime.datetime.now())
session.add(task1)
session.add(task2)
session.add(task3)
session.commit()

# specifies the table (class) to query and returns all the objects
results = session.query(Task).all()
print(results)

# filters the results based on a condition, can add multiple with .filter()
filtered_results = session.query(Task).filter(Task.status == True).all()
print(filtered_results)
# 📝 Task Management API

## 📖 Description

A RESTful API built with FastAPI for managing tasks. This project provides a simple yet powerful interface to create,
read, update, and delete tasks with SQLite database storage.

## ✨ Features

- Create new tasks with title, description, and status
- Retrieve all tasks with pagination support
- Get individual tasks by ID
- Update existing tasks
- Delete tasks
- Automatic timestamp tracking for task creation
- SQLAlchemy ORM for database operations
- Pydantic models for data validation
- RESTful API design

## 🚀 Installation

### Prerequisites

- Python 3.10 or higher

### Setup

1. Clone the repository
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the FastAPI server:
   ```
   fastapi dev main.py
   ```

## 🛣️ API Routes

| Method | Endpoint          | Description                           | Parameters                                             |
|--------|-------------------|---------------------------------------|--------------------------------------------------------|
| GET    | `/`               | Get all tasks with pagination support | `skip` (default: 0), `limit` (default: 100)            |
| GET    | `/task/{task_id}` | Get a specific task by ID             | `task_id` (path parameter)                             |
| POST   | `/task`           | Create a new task                     | Request body: `TaskModel` (title, description, status) |
| PUT    | `/task/{task_id}` | Update an existing task by ID         | `task_id` (path parameter), Request body: `TaskModel`  |
| DELETE | `/task/{task_id}` | Delete a task by ID                   | `task_id` (path parameter)                             |



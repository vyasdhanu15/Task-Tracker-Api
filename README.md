
# Task Tracker API

A simple Task Tracker REST API built using FastAPI and Pydantic.
The application uses an in-memory Python list to store task records.
No database is required.

## Features

- Create a new task
- Retrieve all tasks
- Filter tasks by status
- Update only the status of an existing task
- Pydantic data validation
- HTTP 404 error handling
- Interactive Swagger UI documentation

## Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn

## Project Structure

task-tracker-api/
│
├── controller/
│   └── task_controller.py
│
├── model/
│   └── task_model.py
│
├── routes/
│   └── task_routes.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore

## Installation and Setup

### 1. Clone the repository

git clone <your-github-repository-url>

### 2. Navigate to the project folder

cd task-tracker-api

### 3. Create virtual environment

python -m venv .venv

### 4. Activate virtual environment

Windows PowerShell:

.venv\Scripts\Activate

### 5. Install dependencies

pip install -r requirements.txt

### 6. Run the application

uvicorn main:app --reload

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /tasks | Create a task |
| GET | /tasks | Get all tasks |
| GET | /tasks?status=pending | Filter tasks by status |
| PATCH | /tasks/{task_id}/status | Update task status |

## Allowed Task Status

- pending
- in progress
- completed

## Swagger Documentation

After starting the application, open:

http://127.0.0.1:8000/docs

Use Swagger UI to test all API endpoints.

## Error Handling

- HTTP 404: Task not found
- HTTP 422: Invalid input or validation error

## Data Storage

Tasks are stored in an in-memory Python list.
Data will be lost when the application restarts.

## Author

Task Tracker API Project


from fastapi import FastAPI
from route.task_route import router

app = FastAPI(
    title="Task Tracker API",
    description="Task management using in-memory storage",
    version="1.0"
)

app.include_router(router)


@app.get("/")
def home():
    return {"message": "Welcome to Task Tracker API"}

@app.get("/health")
def health_check():
    return {"status": "Task Tracker API is running"}
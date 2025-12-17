from fastapi import FastAPI
from app.routes import students

app = FastAPI(title="Student Management System", version="1.0")

app.include_router(students.router)

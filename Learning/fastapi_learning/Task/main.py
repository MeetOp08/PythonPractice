from fastapi import  FastAPI
from routers import student,course

app = FastAPI()

@app.get("/")
def home():
    return "Welcome"

@app.get("/about")
def about():
    return "About Page"

app.include_router(student.router)
app.include_router(course.router)



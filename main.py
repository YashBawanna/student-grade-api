# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/")
# def read_root():
#     return {"Hello": "World"}

# @app.get("/items/{item_id}")
# def read_item(item_id: int, q: str | None = None):
#     return {"item_id": item_id, "q": q} 

from fastapi import FastAPI

app = FastAPI()

# Temporary storage (like a database for now)
students = []

# Home route
@app.get("/")
def home():
    return {"message": "Student Grade API is running!"}

# Get all students
@app.get("/students")
def get_all_students():
    return students

# Add a new student
@app.post("/students")
def add_student(name: str, marks: int):
    student = {"id": len(students) + 1, "name": name, "marks": marks}
    students.append(student)
    return {"message": "Student added", "student": student}

# Get one student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    return {"error": "Student not found"}

# Update marks
@app.put("/students/{student_id}")
def update_marks(student_id: int, marks: int):
    for student in students:
        if student["id"] == student_id:
            student["marks"] = marks
            return {"message": "Marks updated", "student": student}
    return {"error": "Student not found"}

# Delete a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for i, student in enumerate(students):
        if student["id"] == student_id:
            students.pop(i)
            return {"message": "Student deleted"}
    return {"error": "Student not found"}

# Pass or Fail result
@app.get("/result/{student_id}")
def get_result(student_id: int):
    for student in students:
        if student["id"] == student_id:
            result = "Pass" if student["marks"] >= 50 else "Fail"
            return {"name": student["name"], "marks": student["marks"], "result": result}
    return {"error": "Student not found"}

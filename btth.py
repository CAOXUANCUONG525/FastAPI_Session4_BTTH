from fastapi import FastAPI
from typing import Optional

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_course():
    return {
        "message": "Lấy danh sách khóa học thành công", 
        "data": courses
    }

@app.get("/courses/search")
def get_course_search(
    mode: Optional[str] = None,
    category: Optional[str] = None
):
    results = courses

    if mode:
        results = [c for c in results if c["mode"].lower() == mode.lower()]

    if category:
        results = [c for c in results if c["category"].lower() == category.lower()]
    
    return {
        "message": "Lọc danh sách khóa học thành công",
        "data": results
    }

@app.get("/courses/{course_id}")
def get_search(course_id: int):
    list_find = [a for a in courses if a["id"] == course_id]
    
    if list_find:
        return {
            "message": "Tìm thấy khóa học",
            "data": list_find[0] 
        }
    else:
        return {
            "message": "Không tìm thấy khóa học"
        }
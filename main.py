# mock data -> Giả lập dữ liệu
# Dữ liệu sau này lưu ở đâu: Database -> MySql
# Không cần tạo mock data nữa ->
# Lấy trực tiếp dữ liệu từ đâu Mysql
# Kiến trúc ORM
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db, engine, Base
from sqlalchemy import text
from model import *
from student_service import create_students,get_all

app = FastAPI(
    title="DEMO ORM Connection Database"
)

Base.metadata.create_all(bind = engine)

@app.get("/test-connections")
def test_connections(db: Session = Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))

        return {
            "status_code": 200,
            "message": "Kết nối thành công"
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail="Kết nối thất bại")
    
@app.post("/students")
def add_students(student: StudentRequetsDTO, db: Session = Depends(get_db)):
    result = create_students(db=db, student=student)

    return result

@app.get("/students")
def get_all_stu(db: Session = Depends(get_db)):
    result = get_all(db)

    return result
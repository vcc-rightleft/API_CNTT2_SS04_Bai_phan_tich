from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

students = [
    {
        "full_name": "Nguyen Van Existing",
        "email": "existing@gmail.com",
        "age": 20,
        "course": "python",
        "phone": "0123456789"
    }
]

class StudentSchema(BaseModel):
    full_name: str | None = None
    email: str | None = None
    age: int
    course: str
    phone: str

@app.post("/students")
def create_student(student: StudentSchema):
    if not student.full_name or student.full_name.strip() == "":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Họ tên học viên không được để trống"
        )
        
    if len(student.full_name) < 3:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Họ tên phải có độ dài tối thiểu là 3 ký tự"
        )
        
    if not student.email or student.email.strip() == "":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email là bắt buộc"
        )
        
    if "@" not in student.email or "." not in student.email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email sai định dạng"
        )
        
    for item in students:
        if item["email"].lower() == student.email.lower():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email đã tồn tại trong hệ thống"
            )
            
    new_student = {
        "full_name": student.full_name,
        "email": student.email,
        "age": student.age,
        "course": student.course,
        "phone": student.phone
    }
    
    students.append(new_student)
    
    return {
        "message": "Thêm học viên thành công!",
        "data": new_student
    }
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
import re
import uuid

app = FastAPI()


class StudentRegister(BaseModel):
    full_name: str = Field(min_length=3)
    email: EmailStr
    age: int = Field(ge=15, le=60)
    phone: str = Field(min_length=10, max_length=11)
    course: str
    note: Optional[str] = Field(default=None, max_length=200)

    @field_validator("full_name")
    @classmethod
    def validate_full_name(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("Full name không được để trống")
        return value.title()

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):
        if not re.fullmatch(r"\d{10,11}", value):
            raise ValueError("Phone chỉ được chứa 10-11 chữ số")
        return value

    @field_validator("course")
    @classmethod
    def validate_course(cls, value):
        return value.strip().lower()

    @field_validator("note")
    @classmethod
    def validate_note(cls, value):
        if value is None:
            return value
        return value.strip().lower()


@app.post("/students/register")
def register_student(student: StudentRegister):
    register_id = "STD-" + str(uuid.uuid4())[:8].upper()

    return {
        "message": "Đăng ký học viên thành công",
        "register_id": register_id,
        "data": {
            "full_name": student.full_name,
            "email": student.email,
            "age": student.age,
            "phone": student.phone,
            "course": student.course,
            "note": student.note
        }
    }
from pydantic import BaseModel
from typing import Optional,EmailStr

class Student(BaseModel):
    name: str = 'vishal'
    age = Optional[int] = None
    email: EmailStr
    cgpa : Float = Field(gt=0, lt=10, default=5, description= 'A decimal value representing the cgpa of the student')

new_student = {}

student = Student(**new_student)

print(student)
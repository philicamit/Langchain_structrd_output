from pydantic import BaseModel
from typing import Optional


# class Student(BaseModel):
#     name: str

# new_student = {'name': "Amit"}

# student = Student(**new_student)

# print(type(student))


class Student(BaseModel):
    name: str = "Amit"
    age: Optional[int] = None

new_student = {'age': 30}

student = Student(**new_student)

print(student)

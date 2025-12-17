from pydantic import BaseModel, Field
from typing import List


class StudentSchema(BaseModel):
    student_id: int = Field(description="Student ID is required")
    first_name: str = Field(description="First name is required")
    last_name: str = Field(description="Last name is required")
    age: int = Field(description="Age is required")
    class_name: str = Field(description="Class name is required")
    section: str = Field(description="Section is required")
    phone_number: str = Field(description="Phone number is required")


class StudentUpdateSchema(BaseModel):
    first_name: str = Field(None, description="First name")
    last_name: str = Field(None, description="Last name")
    age: int = Field(None, description="Age")
    class_name: str = Field(None, description="Class name")
    section: str = Field(None, description="Section")
    phone_number: str = Field(None, description="Phone number")


class BulkStudentSchema(BaseModel):
    students: List[StudentSchema] = Field(description="List of students to create")

from pydantic import BaseModel
from typing import List
from .course import CourseBriefResponse

class StudentCoursesResponse(BaseModel):
    student_id: int
    full_name: str
    courses: List[CourseBriefResponse]

    class Config:
        from_attributes = True
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from schemas import EnrollmentCreate, EnrollmentResponse, StudentCoursesResponse

from services.enrollment_service import enroll_student_to_course, get_student_courses_list

router = APIRouter()

@router.post("/enrollments", response_model=EnrollmentResponse, status_code=status.HTTP_201_CREATED)
def enroll_course(payload: EnrollmentCreate, db: Session = Depends(get_db)):
    return enroll_student_to_course(payload, db)  

@router.get("/students/{student_id}/courses", response_model=StudentCoursesResponse)
def get_student_courses(student_id: int, db: Session = Depends(get_db)):
    return get_student_courses_list(student_id, db)  
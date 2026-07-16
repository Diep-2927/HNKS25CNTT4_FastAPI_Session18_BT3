# services/enrollment_service.py
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import datetime
from models import Student, Course, Enrollment
from schemas import EnrollmentCreate

from .validators import validate_student_exists_and_active, validate_course_exists_and_open, validate_duplicate_enrollment, validate_course_capacity


def enroll_student_to_course(payload: EnrollmentCreate, db: Session):
    student = validate_student_exists_and_active(payload.student_id, db)
    course = validate_course_exists_and_open(payload.course_id, db)
    validate_duplicate_enrollment(payload.student_id, payload.course_id, db)
    validate_course_capacity(course, db)

    new_enrollment = Enrollment(
        student_id=payload.student_id,
        course_id=payload.course_id,
        enrolled_at=datetime.now()
    )
    
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)
    return new_enrollment


def get_student_courses_list(student_id: int, db: Session):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Sinh viên không tồn tại."
        )

    enrollments = db.query(Enrollment).filter(Enrollment.student_id == student_id).all()
    courses_list = [enrollment.course for enrollment in enrollments]

    return {
        "student_id": student.id,
        "full_name": student.full_name,
        "courses": courses_list
    }
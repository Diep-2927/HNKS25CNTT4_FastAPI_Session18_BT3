# services/validators.py
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models import Student, Course, Enrollment

def validate_student_exists_and_active(student_id: int, db: Session):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Sinh viên không tồn tại."
        )
    if student.status != "ACTIVE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Sinh viên không còn hoạt động (INACTIVE)."
        )
    return student


def validate_course_exists_and_open(course_id: int, db: Session):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Khóa học không tồn tại."
        )
    if course.status != "OPEN":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Khóa học đã đóng đăng ký (CLOSED)."
        )
    return course


def validate_duplicate_enrollment(student_id: int, course_id: int, db: Session):
    existing_enrollment = db.query(Enrollment).filter(
        Enrollment.student_id == student_id,
        Enrollment.course_id == course_id
    ).first()
    
    if existing_enrollment:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Sinh viên đã đăng ký khóa học này trước đó."
        )


def validate_course_capacity(course: Course, db: Session):
    current_students_count = db.query(Enrollment).filter(
        Enrollment.course_id == course.id
    ).count()

    if current_students_count >= course.max_students:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Khóa học đã đầy thành viên, không thể đăng ký thêm."
        )
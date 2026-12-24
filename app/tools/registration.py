from app.db.connection import SessionLocal
from app.db.models import Course, Enrollment, Request, Student

# these functions only create requests (status = pending)
# nothing changes in enrollments until the advisor approves


def request_add_course(student_id: int, course_code: str) -> dict:
    """Create a pending request to add a course for a student."""
    with SessionLocal() as session:
        student = session.get(Student, student_id)
        course = session.get(Course, course_code)

        # check 1: the course exists
        if course is None:
            return {"error": "course not found"}

        # check 2: not for a higher level
        if course.level > student.level:
            return {"error": "this course is for a higher level"}

        # check 3: not taking it now (no grade = taking it now)
        current = (
            session.query(Enrollment)
            .filter(Enrollment.student_id == student_id)
            .filter(Enrollment.course_code == course_code)
            .filter(Enrollment.grade.is_(None))
            .first()
        )
        if current:
            return {"error": "student is already taking this course"}

        # all good: save the request
        request = Request(student_id=student_id, type="add", course_code=course_code)
        session.add(request)
        session.commit()
        return {"request_id": request.id, "status": request.status}


def request_drop_course(student_id: int, course_code: str) -> dict:
    """Create a pending request to drop a course the student is taking now."""
    with SessionLocal() as session:
        # can only drop a course he is taking now
        current = (
            session.query(Enrollment)
            .filter(Enrollment.student_id == student_id)
            .filter(Enrollment.course_code == course_code)
            .filter(Enrollment.grade.is_(None))
            .first()
        )
        if current is None:
            return {"error": "student is not taking this course"}

        # save the request, the course is not deleted yet
        request = Request(student_id=student_id, type="drop", course_code=course_code)
        session.add(request)
        session.commit()
        return {"request_id": request.id, "status": request.status}


def request_certificate(student_id: int) -> dict:
    """Create a pending request for an enrollment certificate."""
    with SessionLocal() as session:
        # no course here, course_code stays empty
        request = Request(student_id=student_id, type="certificate")
        session.add(request)
        session.commit()
        return {"request_id": request.id, "status": request.status}

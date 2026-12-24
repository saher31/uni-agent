from app.db.connection import SessionLocal
from app.db.models import Course, Enrollment, Fee, Schedule


def get_grades(student_id: int) -> list[dict]:
    """Get the grades of all finished courses for a student."""
    with SessionLocal() as session:
        rows = (
            session.query(Enrollment, Course)
            .join(Course)
            .filter(Enrollment.student_id == student_id)
            .filter(Enrollment.grade.is_not(None))
            .order_by(Enrollment.semester)
            .all()
        )
        return [
            {"course": course.name, "semester": enrollment.semester, "grade": enrollment.grade}
            for enrollment, course in rows
        ]

def get_schedule(student_id: int) -> list[dict]:
    """Get the lecture times and exam dates of the student's current courses."""
    with SessionLocal() as session:
        rows = (
            session.query(Course, Schedule)
            .join(Schedule)
            .join(Enrollment)
            .filter(Enrollment.student_id == student_id)
            .filter(Enrollment.grade.is_(None))  # no grade = taking it now
            .all()
        )    
        result = []
        for course, schedule in rows:
            result.append({
                "course": course.name,
                "day": schedule.day,
                "time": str(schedule.start_time),
                "room": schedule.room,
                "exam_date": str(course.exam_date) if course.exam_date else "not announced yet",
            })
        return result    

def get_fees(student_id: int) -> list[dict]:
    """Get the required, paid and remaining fees for a student."""
    with SessionLocal() as session:
        rows = session.query(Fee).filter(Fee.student_id == student_id).all()
        result = []
        for fee in rows:
            result.append({
                "semester": fee.semester,
                "amount": fee.amount,
                "paid": fee.paid,
                "remaining": fee.amount - fee.paid,
            })
        return result

import random
from datetime import date, time

from app.db.connection import SessionLocal
from app.db.models import Student, Course, Enrollment, Schedule, Fee

# same random data every run
random.seed(42)

# lists to pick random values from
FIRST = ["Ahmed", "Mona", "Omar", "Sara", "Youssef", "Nour", "Karim", "Salma"]
LAST = ["Ali", "Samy", "Hassan", "Mostafa", "Ibrahim", "Fathy"]
DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"]
GRADES = ["A", "B+", "B", "C+", "C", "D", "F"]

# 8 courses: 2 for each level
# AI402 has no exam date on purpose, to test the agent later
courses = [
    Course(code="CS101", name="Introduction to Programming", credit_hours=3, level=1, exam_date=date(2027, 1, 10)),
    Course(code="MA101", name="Calculus", credit_hours=3, level=1, exam_date=date(2027, 1, 13)),
    Course(code="CS201", name="Data Structures", credit_hours=3, level=2, exam_date=date(2027, 1, 11)),
    Course(code="CS202", name="Operating Systems", credit_hours=3, level=2, exam_date=date(2027, 1, 14)),
    Course(code="AI301", name="Machine Learning", credit_hours=3, level=3, exam_date=date(2027, 1, 12)),
    Course(code="CS301", name="Databases", credit_hours=3, level=3, exam_date=date(2027, 1, 16)),
    Course(code="AI401", name="Natural Language Processing", credit_hours=3, level=4, exam_date=date(2027, 1, 17)),
    Course(code="AI402", name="Computer Vision", credit_hours=2, level=4, exam_date=None),
]

# 20 random students: ids 2022001 to 2022020
students = []
for i in range(1, 21):
    student = Student(
        id=2022000 + i,
        name=f"{random.choice(FIRST)} {random.choice(LAST)}",
        email=f"{2022000 + i}@example.com",
        department=random.choice(["AI", "CS"]),
        level=i % 4 + 1,  # remainder of i / 4, plus 1 -> level 1 to 4 (5 students each)
    )
    students.append(student)

# 2 fixed students, easy to remember when testing (total = 22)
students.append(Student(id=2022021, name="Saher Elshewikh", email="2022021@example.com", department="AI", level=4))
students.append(Student(id=2022022, name="Nora Ibrahim", email="2022022@example.com", department="CS", level=3))

with SessionLocal() as session:
    # send students and courses first, the other tables point to them
    session.add_all(students + courses)
    session.flush()  # sent to Postgres, but not final yet

    # one lecture per course
    for course in courses:
        session.add(Schedule(
            course_code=course.code,
            day=random.choice(DAYS),
            start_time=time(random.choice([9, 11, 13])),
            room=f"Room {random.randint(1, 10)}",
        ))

    for student in students:
        # fees: paid nothing, half, or all
        session.add(Fee(student_id=student.id, semester="2026-fall", amount=20000, paid=random.choice([0, 10000, 20000])))

        # courses of the student's level and the levels before it
        # rows per student: level 1 = 2, level 2 = 4, level 3 = 6, level 4 = 8 (total = 114)
        for course in courses:
            if course.level > student.level:
                continue  # higher level, skip it
            years_ago = student.level - course.level  # 0 = taking it now
            session.add(Enrollment(
                student_id=student.id,
                course_code=course.code,
                semester=f"{2026 - years_ago}-fall",
                grade=None if years_ago == 0 else random.choice(GRADES),  # no grade yet for current courses
            ))

    # save everything for good
    session.commit()

# the requests table stays empty, students fill it through the agent
print("data added")
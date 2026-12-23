from datetime import date, time, datetime
from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class Student(Base):
    __tablename__ = "students"
    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=False)
    name: Mapped[str]
    email: Mapped[str]
    department: Mapped[str]
    level: Mapped[int]

class Course(Base):
    __tablename__ = "courses"
    code: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str]
    credit_hours: Mapped[int]
    level: Mapped[int]
    exam_date: Mapped[date | None] 

class Enrollment(Base):
    __tablename__ = "enrollments"
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"), primary_key=True)
    course_code: Mapped[str] = mapped_column(ForeignKey("courses.code"), primary_key=True)
    semester: Mapped[str] = mapped_column(primary_key=True)
    grade: Mapped[str | None]

class Schedule(Base):
    __tablename__ = "schedule"
    id: Mapped[int] = mapped_column(primary_key=True)
    course_code: Mapped[str] = mapped_column(ForeignKey("courses.code"))
    day: Mapped[str]
    start_time: Mapped[time]
    room: Mapped[str]

class Fee(Base):
    __tablename__ = "fees"
    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"))
    semester: Mapped[str]
    amount: Mapped[int]
    paid: Mapped[int] = mapped_column(default=0)    

class Request(Base):
    __tablename__ = "requests"
    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"))
    type: Mapped[str]
    course_code: Mapped[str | None] = mapped_column(ForeignKey("courses.code"))
    status: Mapped[str] = mapped_column(default="pending")
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

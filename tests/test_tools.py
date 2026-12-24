from app.tools.records import get_fees, get_grades, get_schedule
from app.tools.registration import request_add_course, request_drop_course


def test_records():
    assert len(get_grades(2022021)) == 6
    assert len(get_schedule(2022021)) == 2
    assert len(get_fees(2022021)) == 1


def test_students_are_separate():
    assert get_schedule(2022021) != get_schedule(2022022)


def test_wrong_requests():
    assert "error" in request_add_course(2022021, "AI401")
    assert "error" in request_drop_course(2022021, "CS101")
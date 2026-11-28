
from student import get_student_details

def test_student_details():
    student = get_student_details(
        "Rahul",
        "BCA101",
        "ABC College",
        "Bengaluru",
        "rahul@example.com"
    )

    assert student["name"] == "Rahul"
    assert student["usn"] == "BCA101"
    assert student["college"] == "ABC College"
    assert student["city"] == "Bengaluru"
    assert student["email"] == "rahul@example.com"

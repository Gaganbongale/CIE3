from student import student_registration_details

def test_student_registration_details():
    expected_output = (
        "student name: alice\n"
        "student_ID: 101\n"
        "course: commerce\n"
        "year : 2025"
    )
    assert student_registration_details("alice", "101", "commerce", "2025") == expected_output

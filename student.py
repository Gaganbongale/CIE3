import sys

def student_registration_details(name, stud_id, course, year):
    result = (
        f"student name: {name}\n"
        f"student_ID: {stud_id}\n"
        f"course: {course}\n"
        f"year : {year}"
    )
    return result


if __name__ == "__main__":
    if len(sys.argv) == 5:
        name = sys.argv[1]
        stud_id = sys.argv[2]
        course = sys.argv[3]
        year = sys.argv[4]
        print("User provided input values:")
    else:
        print("No input given. Using default values:")
        name = "alice"
        stud_id = "101"
        course = "commerce"
        year = "2025"

    print(student_registration_details(name, stud_id, course, year))

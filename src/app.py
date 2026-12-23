from db import initialize_database
from queries import (
    list_student_courses,
    enroll_student,
    search_students,
    course_enrolment_count,
)

def main():
    initialize_database()
    print("\nStudent Course Management")
    print("1. List a student's courses")
    print("2. Enrol a student in a course")
    print("3. Search students")
    print("4. Show course enrolment count")
    choice = input("Choose an option: ").strip()

    try:
        if choice == "1":
            student_id = int(input("Student ID: "))
            rows = list_student_courses(student_id)
            if not rows:
                print("No enrolments found for this student.")
            for row in rows:
                print(f"{row['name']} -> {row['course_name']} (enrolled {row['enrolled_on']})")
        elif choice == "2":
            student_id = int(input("Student ID: "))
            course_id = int(input("Course ID: "))
            enroll_student(student_id, course_id)
            print("Student enrolled successfully.")
        elif choice == "3":
            keyword = input("Name or email keyword: ").strip()
            for row in search_students(keyword):
                print(f"{row['student_id']}: {row['name']} - {row['email']}")
        elif choice == "4":
            course_id = int(input("Course ID: "))
            row = course_enrolment_count(course_id)
            if row:
                print(f"{row['course_name']}: {row['student_count']} student(s)")
            else:
                print("Course not found.")
        else:
            print("Invalid option.")
    except ValueError:
        print("Please enter a valid numeric ID.")
    except Exception as error:
        print(f"Could not complete the operation: {error}")

if __name__ == "__main__":
    main()

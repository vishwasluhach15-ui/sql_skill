from db import connect

def list_student_courses(student_id):
    # Parameterised query: user input is passed separately from SQL.
    sql = '''
        SELECT s.student_id, s.name, c.course_id, c.course_name, e.enrolled_on
        FROM students AS s
        JOIN enrollments AS e ON e.student_id = s.student_id
        JOIN courses AS c ON c.course_id = e.course_id
        WHERE s.student_id = ?
        ORDER BY c.course_name
    '''
    with connect() as connection:
        return connection.execute(sql, (student_id,)).fetchall()

def enroll_student(student_id, course_id):
    sql = '''
        INSERT INTO enrollments (student_id, course_id)
        VALUES (?, ?)
    '''
    with connect() as connection:
        connection.execute(sql, (student_id, course_id))

def search_students(keyword):
    sql = '''
        SELECT student_id, name, email
        FROM students
        WHERE name LIKE ? OR email LIKE ?
        ORDER BY name
    '''
    pattern = f"%{keyword}%"
    with connect() as connection:
        return connection.execute(sql, (pattern, pattern)).fetchall()

def course_enrolment_count(course_id):
    sql = '''
        SELECT c.course_name, COUNT(e.enrollment_id) AS student_count
        FROM courses AS c
        LEFT JOIN enrollments AS e ON e.course_id = c.course_id
        WHERE c.course_id = ?
        GROUP BY c.course_id, c.course_name
    '''
    with connect() as connection:
        return connection.execute(sql, (course_id,)).fetchone()

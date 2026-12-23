# Student Course Management System

A small SQL-backed project built with **Python 3** and **SQLite**. It manages students, courses, and enrolments, and demonstrates relational database design, constraints, joins, aggregate queries, and parameterised SQL.

## Features

- View all courses registered by a student.
- Enrol a student in a course.
- Search students by name or email.
- View the number of students enrolled in a course.
- Enforce primary keys, foreign keys, unique values, and credit limits.

## Database design

The project has three tables:

- `students`: one row per student; `student_id` is the primary key and `email` is unique.
- `courses`: one row per course; `course_id` is the primary key.
- `enrollments`: connects students and courses. It has foreign keys to both parent tables and a unique constraint on `(student_id, course_id)` to prevent duplicate enrolments.

Relationship: **students many-to-many courses**, implemented through `enrollments`.

## Project structure

```text
student-course-management/
├── README.md
├── sql/
│   ├── schema.sql
│   └── seed.sql
└── src/
    ├── app.py
    ├── db.py
    └── queries.py
```

The SQLite database file (`students.db`) is created locally the first time the app runs. It is not required in the repository.

## Requirements

- Python 3.9 or newer
- No third-party packages (SQLite is included with Python)

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/student-course-management.git
   cd student-course-management
   ```

2. Run the application:

   ```bash
   python src/app.py
   ```

The app creates the database, applies `sql/schema.sql`, inserts sample records from `sql/seed.sql`, and displays the menu.

To initialise the database without opening the menu:

```bash
python src/db.py
```

To reset your local sample database, stop the app, delete `students.db`, and run it again.

## Sample queries

The Python functions in `src/queries.py` execute these parameterised SQL statements.

### 1. List courses for one student

```sql
SELECT s.name, c.course_name, e.enrolled_on
FROM students AS s
JOIN enrollments AS e ON e.student_id = s.student_id
JOIN courses AS c ON c.course_id = e.course_id
WHERE s.student_id = ?;
```

Example parameter: `(1,)`

### 2. Enrol a student

```sql
INSERT INTO enrollments (student_id, course_id)
VALUES (?, ?);
```

Example parameters: `(2, 102)`

### 3. Search students

```sql
SELECT student_id, name, email
FROM students
WHERE name LIKE ? OR email LIKE ?;
```

Example parameters: `('%Rahul%', '%Rahul%')`

### 4. Count enrolments in a course

```sql
SELECT c.course_name, COUNT(e.enrollment_id) AS student_count
FROM courses AS c
LEFT JOIN enrollments AS e ON e.course_id = c.course_id
WHERE c.course_id = ?
GROUP BY c.course_id, c.course_name;
```

Example parameter: `(101,)`

**Security note:** All values supplied by users are passed through placeholders (`?`) rather than concatenated into SQL strings. This helps prevent SQL injection.

## Example seed data

| Student ID | Name | Email |
|---:|---|---|
| 1 | Rahul Sharma | rahul@example.com |
| 2 | Aman Verma | aman@example.com |
| 3 | Priya Singh | priya@example.com |

| Course ID | Course | Credits |
|---:|---|---:|
| 101 | Database Management Systems | 4 |
| 102 | Data Structures | 4 |
| 103 | Computer Networks | 3 |

## What this project demonstrates

- Relational schema design and many-to-many relationships.
- Primary keys, foreign keys, `UNIQUE`, `NOT NULL`, and `CHECK` constraints.
- `JOIN`, `WHERE`, `LIKE`, `COUNT`, and `GROUP BY`.
- Parameterised queries and basic SQL injection prevention.
- Organising SQL schema, seed data, application logic, and documentation.

## Possible improvements

- Add student/course creation and deletion screens.
- Add automated tests.
- Add pagination and a web interface.
- Add role-based access for an administrator.

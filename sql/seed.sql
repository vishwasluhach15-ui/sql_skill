INSERT OR IGNORE INTO students (student_id, name, email) VALUES
    (1, 'Rahul Sharma', 'rahul@example.com'),
    (2, 'Aman Verma', 'aman@example.com'),
    (3, 'Priya Singh', 'priya@example.com');

INSERT OR IGNORE INTO courses (course_id, course_name, credits) VALUES
    (101, 'Database Management Systems', 4),
    (102, 'Data Structures', 4),
    (103, 'Computer Networks', 3);

INSERT OR IGNORE INTO enrollments (student_id, course_id) VALUES
    (1, 101),
    (1, 102),
    (2, 101),
    (3, 103);

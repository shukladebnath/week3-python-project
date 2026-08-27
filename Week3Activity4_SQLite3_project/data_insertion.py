import sqlite3

# Connect to the existing SQLite database
def create_connection():
    conn = sqlite3.connect("university.db")
    return conn


# Insert Lecturer Data
def insert_lecturers():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO lecturers VALUES(1, 'John', 'Smith', 'john.smith@example.com')")
    cursor.execute("INSERT INTO lecturers VALUES(2, 'Sarah', 'Brown', 'sarah.brown@example.com')")

    conn.commit()
    conn.close()

    print("Lecturers inserted successfully!")


# Insert course data
def insert_courses():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO courses VALUES(1, 'SE101', 'Software Engineering', 15, 1)")
    cursor.execute("INSERT INTO courses VALUES(2, 'RM101', 'Research Method', 15, 1)")
    cursor.execute("INSERT INTO courses VALUES(3, 'QC101', 'Quantum Computing', 15, 2)")

    conn.commit()
    conn.close()

    print("Courses inserted successfully!")


# Insert student data
def insert_students():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO students VALUES(1001, 'James', 'Wilson', '2002-03-15')")
    cursor.execute("INSERT INTO students VALUES(1002, 'Emma', 'Taylor', '2001-07-22')")
    cursor.execute("INSERT INTO students VALUES(1003, 'Oliver', 'Brown', '2003-01-10')")
    cursor.execute("INSERT INTO students VALUES(1004, 'Sophia', 'Davis', '2002-11-05')")
    cursor.execute("INSERT INTO students VALUES(1005, 'William', 'Miller', '2001-09-18')")

    conn.commit()
    conn.close()

    print("Students inserted successfully!")


# Insert enrollment data
def insert_enrollments():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO enrollments VALUES (1, 1001, 1, '2026-08-01')")
    cursor.execute("INSERT INTO enrollments VALUES (2, 1001, 2, '2026-08-01')")
    cursor.execute("INSERT INTO enrollments VALUES (3, 1001, 3, '2026-08-01')")
    cursor.execute("INSERT INTO enrollments VALUES (4, 1002, 1, '2026-08-02')")
    cursor.execute("INSERT INTO enrollments VALUES (5, 1002, 2, '2026-08-02')")
    cursor.execute("INSERT INTO enrollments VALUES (6, 1003, 2, '2026-08-03')")
    cursor.execute("INSERT INTO enrollments VALUES (7, 1004, 1, '2026-08-04')")
    cursor.execute("INSERT INTO enrollments VALUES (8, 1004, 3, '2026-08-04')")
    cursor.execute("INSERT INTO enrollments VALUES (9, 1005, 3, '2026-08-05')")

    conn.commit()
    conn.close()

    print("Enrollment records inserted successfully!")


# Insert all sample data
insert_lecturers()
insert_courses()
insert_students()
insert_enrollments()

print("All sample data inserted successfully!")

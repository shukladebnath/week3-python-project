import sqlite3


# Create a connection to the SQLite Database
def create_connection():
    conn = sqlite3.connect("university.db")
    return conn


# Create all required tables
def create_tables():
    conn = create_connection()
    cursor = conn.cursor()

    # Create Student table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            birth_date TEXT
        )
    ''')

    # Create Lecturer table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS lecturers (
            lecturer_id INTEGER PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT
        )
    ''')

    # Create Course table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS courses (
            course_id INTEGER PRIMARY KEY,
            course_code TEXT NOT NULL UNIQUE,
            course_name TEXT NOT NULL,
            credits INTEGER,
            lecturer_id INTEGER,
            FOREIGN KEY (lecturer_id)
                REFERENCES lecturers(lecturer_id)
        )
    ''')

    # Create Enrollment table
    # This table connects students and courses
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS enrollments (
            enrollment_id INTEGER PRIMARY KEY,
            student_id INTEGER NOT NULL,
            course_id INTEGER NOT NULL,
            enrollment_date TEXT,
            FOREIGN KEY (student_id)
                REFERENCES students(student_id),
            FOREIGN KEY (course_id)
                REFERENCES courses(course_id)
        )
    ''')

    # Save the changes
    conn.commit()

    # Close the database connection
    conn.close()

    # Display success message
    print("Database and tables created successfully!")


# Run the function
create_tables()
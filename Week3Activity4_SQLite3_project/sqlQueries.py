import sqlite3

# Connect to the database
conn = sqlite3.connect("university.db")

# Create a cursor object
cursor = conn.cursor()


# Q1: How many students are registered in each course?

cursor.execute("""
    SELECT
        courses.course_name,
        COUNT(enrollments.student_id) AS number_of_students
    FROM courses
    LEFT JOIN enrollments
        ON courses.course_id = enrollments.course_id
    GROUP BY courses.course_id, courses.course_name
""")

results = cursor.fetchall()

# Display the result for Question 1
print("\nQ1: Number of students registered in each course:")

for course in results:
    print(course[0], "-", course[1], "students")

# Q2: List the names and student IDs of students who have enrolled in more than one Course.

cursor.execute("""
    SELECT
        students.student_id,
        students.first_name,
        students.last_name
    FROM students
    JOIN enrollments
        ON students.student_id = enrollments.student_id
    GROUP BY
        students.student_id,
        students.first_name,
        students.last_name
    HAVING COUNT(enrollments.course_id) > 1
""")

results = cursor.fetchall()

# Display the result for Question 2
print("\nQ2: Students who have enrolled in more than one course:")

#for student in results:
#    print(student[0], "-", student[1], student[2])

for student in results:
    student_id = student[0]
    first_name = student[1]
    last_name = student[2]

    print(student_id, "-", first_name, last_name)

# Close the connection
conn.close()
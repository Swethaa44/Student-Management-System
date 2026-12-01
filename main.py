
import sqlite3

# Connect to database
connection = sqlite3.connect("students.db")
cursor = connection.cursor()

# Create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    department TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
""")

connection.commit()


# Function to add a student
def add_student():

    print("\n--- Add Student ---")

    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    department = input("Enter department: ")
    email = input("Enter email: ")

    try:
        cursor.execute(
            "INSERT INTO students (name, age, department, email) VALUES (?, ?, ?, ?)",
            (name, age, department, email)
        )

        connection.commit()
        print("Student added successfully!")

    except sqlite3.IntegrityError:
        print("Email already exists!")


# Function to view all students
def view_students():

    print("\n--- Student Records ---")

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if records:
        for student in records:
            print(student)
    else:
        print("No student records found!")


# Function to search a student
def search_student():

    print("\n--- Search Student ---")

    student_id = int(input("Enter student ID: "))

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("Student found:", student)
    else:
        print("Student not found!")


# Function to update student
def update_student():

    print("\n--- Update Student ---")

    student_id = int(input("Enter student ID: "))

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("Student found:", student)

        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        department = input("Enter new department: ")
        email = input("Enter new email: ")

        try:
            cursor.execute("""
                UPDATE students
                SET name = ?, age = ?, department = ?, email = ?
                WHERE id = ?
            """, (name, age, department, email, student_id))

            connection.commit()
            print("Student updated successfully!")

        except sqlite3.IntegrityError:
            print("Email already exists!")

    else:
        print("Student not found!")


# Function to delete a student
def delete_student():

    print("\n--- Delete Student ---")

    student_id = int(input("Enter student ID: "))

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# Main menu
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")


connection.close()

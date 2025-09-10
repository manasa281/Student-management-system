import sqlite3

# ---------- Database Setup ----------
def create_connection():
    conn = sqlite3.connect("students.db")
    return conn

def create_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            roll_no INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            course TEXT NOT NULL,
            marks INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# ---------- CRUD Operations ----------
def add_student(roll_no, name, course, marks):
    conn = create_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO students VALUES (?, ?, ?, ?)", 
                       (roll_no, name, course, marks))
        conn.commit()
        print("\n✅ Student added successfully!")
    except sqlite3.IntegrityError:
        print("\n⚠️ Roll number already exists! Use a different one.")
    finally:
        conn.close()

def view_students():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    conn.close()

    if rows:
        print("\n--- Student Records ---")
        for row in rows:
            print(f"Roll No: {row[0]}, Name: {row[1]}, Course: {row[2]}, Marks: {row[3]}")
    else:
        print("\n⚠️ No records found.")

def update_student_marks(roll_no, new_marks):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET marks=? WHERE roll_no=?", (new_marks, roll_no))
    conn.commit()
    if cursor.rowcount > 0:
        print("\n✅ Marks updated successfully!")
    else:
        print("\n⚠️ Student not found.")
    conn.close()

def delete_student(roll_no):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE roll_no=?", (roll_no,))
    conn.commit()
    if cursor.rowcount > 0:
        print("\n✅ Student deleted successfully!")
    else:
        print("\n⚠️ Student not found.")
    conn.close()

# ---------- Menu ----------
def main():
    create_table()  # ensures table is ready
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student Marks")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice (1-5): ")

        if choice == "1":
            roll_no = int(input("Enter Roll No: "))
            name = input("Enter Name: ")
            course = input("Enter Course: ")
            marks = int(input("Enter Marks: "))
            add_student(roll_no, name, course, marks)

        elif choice == "2":
            view_students()

        elif choice == "3":
            roll_no = int(input("Enter Roll No to update: "))
            new_marks = int(input("Enter new Marks: "))
            update_student_marks(roll_no, new_marks)

        elif choice == "4":
            roll_no = int(input("Enter Roll No to delete: "))
            delete_student(roll_no)

        elif choice == "5":
            print("\n👋 Exiting program. Goodbye!")
            break

        else:
            print("\n⚠️ Invalid choice! Please enter 1-5.")

if __name__ == "__main__":
    main()

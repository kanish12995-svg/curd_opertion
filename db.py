import sqlite3


# ---------- STEP 1: Connect to database ----------

def get_connection():
    conn = sqlite3.connect("students.db")
    return conn

print("Program is working!")

# ---------- STEP 2: Create table ----------
def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            course TEXT
        )
    """)

    conn.commit()
    conn.close()


# ---------- STEP 3: CREATE ----------
def create_student(name, age, course):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (name, age, course)
    )

    conn.commit()
    conn.close()

    print(f"Student '{name}' added successfully.")


# ---------- STEP 4: READ ALL ----------
def read_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    conn.close()

    print("\n----- Students -----")

    if len(rows) == 0:
        print("No records found.")
    else:
        for row in rows:
            print(f"ID: {row[0]}")
            print(f"Name: {row[1]}")
            print(f"Age: {row[2]}")
            print(f"Course: {row[3]}")
            print("--------------------")


# ---------- STEP 5: READ BY ID ----------
def read_student_by_id(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id=?",
        (student_id,)
    )

    row = cursor.fetchone()

    conn.close()

    return row


# ---------- STEP 6: UPDATE ----------
def update_student(student_id, new_age=None, new_course=None):
    conn = get_connection()
    cursor = conn.cursor()

    if new_age is not None:
        cursor.execute(
            "UPDATE students SET age=? WHERE id=?",
            (new_age, student_id)
        )

    if new_course is not None:
        cursor.execute(
            "UPDATE students SET course=? WHERE id=?",
            (new_course, student_id)
        )

    conn.commit()
    conn.close()

    print("Student updated successfully.")


# ---------- STEP 7: DELETE ----------
def delete_student(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    print("Student deleted successfully.")


# ---------- MAIN ----------
if __name__ == "__main__":

    create_table()

    # CREATE
    create_student("Kanu", 24, "MCA")
    create_student("Rahul", 22, "B.Tech")

    # READ
    read_students()

    # UPDATE
    update_student(1, new_age=25)

    print("\nAfter Update:")
    read_students()

    # DELETE
    delete_student(2)

    print("\nAfter Delete:")
    read_students()
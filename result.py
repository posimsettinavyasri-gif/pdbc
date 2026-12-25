import mysql.connector

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        port=3307,
        user="root",
        password="Navya@123",
        database="student_management"
    )


def add_marks():
    con = connect_db()
    cur = con.cursor()

    roll_no = int(input("Enter Student Roll Number: "))
    subject_id = int(input("Enter Subject ID: "))
    exam_id = int(input("Enter Exam ID: "))
    marks_obtained = float(input("Enter Marks Obtained: "))
    max_marks = float(input("Enter Maximum Marks: "))

    query = """
    INSERT INTO marks
    (roll_no, subject_id, exam_id, marks_obtained, max_marks)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (roll_no, subject_id, exam_id, marks_obtained, max_marks)
    cur.execute(query, values)
    con.commit()

    print("Marks Added Successfully!")

    cur.close()
    con.close()


def view_marks():
    con = connect_db()
    cur = con.cursor()

    cur.execute("SELECT * FROM marks")
    records = cur.fetchall()

    if records:
        for row in records:
            print(row)
    else:
        print("No Marks Found!")

    cur.close()
    con.close()


def update_marks():
    con = connect_db()
    cur = con.cursor()

    mark_id = int(input("Enter Marks ID: "))
    marks_obtained = float(input("Enter New Marks: "))
    max_marks = float(input("Enter Maximum Marks: "))

    query = """
    UPDATE marks
    SET marks_obtained = %s, max_marks = %s
    WHERE id = %s
    """

    cur.execute(query, (marks_obtained, max_marks, mark_id))
    con.commit()

    if cur.rowcount > 0:
        print("Marks Updated Successfully!")
    else:
        print("Marks ID Not Found!")

    cur.close()
    con.close()


def delete_marks():
    con = connect_db()
    cur = con.cursor()

    mark_id = int(input("Enter Marks ID to Delete: "))

    cur.execute("DELETE FROM marks WHERE id = %s", (mark_id,))
    con.commit()

    if cur.rowcount > 0:
        print("Marks Deleted Successfully!")
    else:
        print("Marks ID Not Found!")

    cur.close()
    con.close()
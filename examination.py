import mysql.connector


def connect_db():
    return mysql.connector.connect(
        host="localhost",
        port=3307,
        user="root",
        password="Navya@123",
        database="student_management"
    )


# ADD EXAMINATION
def add_exam():
    con = connect_db()
    cur = con.cursor()

    exam_name = input("Enter Exam Name: ")
    exam_date = input("Enter Exam Date (YYYY-MM-DD): ")

    query = """
    INSERT INTO examinations (exam_name, exam_date)
    VALUES (%s, %s)
    """

    values = (exam_name, exam_date)

    cur.execute(query, values)
    con.commit()

    print("Examination Added Successfully!")

    cur.close()
    con.close()


# VIEW EXAMINATIONS
def view_exams():
    con = connect_db()
    cur = con.cursor()

    cur.execute("SELECT * FROM examinations")
    records = cur.fetchall()

    if records:
        for row in records:
            print(row)
    else:
        print("No Examinations Found!")

    cur.close()
    con.close()


# UPDATE EXAMINATION
def update_exam():
    con = connect_db()
    cur = con.cursor()

    exam_id = int(input("Enter Exam ID: "))
    exam_name = input("Enter New Exam Name: ")
    exam_date = input("Enter New Exam Date (YYYY-MM-DD): ")

    query = """
    UPDATE examinations
    SET exam_name = %s, exam_date = %s
    WHERE exam_id = %s
    """

    values = (exam_name, exam_date, exam_id)

    cur.execute(query, values)
    con.commit()

    if cur.rowcount > 0:
        print("Examination Updated Successfully!")
    else:
        print("Examination Not Found!")

    cur.close()
    con.close()


# DELETE EXAMINATION
def delete_exam():
    con = connect_db()
    cur = con.cursor()

    exam_id = int(input("Enter Exam ID to Delete: "))

    query = "DELETE FROM examinations WHERE exam_id = %s"

    cur.execute(query, (exam_id,))
    con.commit()

    if cur.rowcount > 0:
        print("Examination Deleted Successfully!")
    else:
        print("Examination Not Found!")

    cur.close()
    con.close()
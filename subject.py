import mysql.connector


def connect_db():
    return mysql.connector.connect(
        host="localhost",
        port=3307,
        user="root",
        password="Navya@123",
        database="student_management"
    )


# ADD SUBJECT
def add_subject():
    con = connect_db()
    cur = con.cursor()

    name = input("Enter Subject Name: ")

    query = """
    INSERT INTO subjects (subject_name)
    VALUES (%s)
    """

    cur.execute(query, (name,))
    con.commit()

    print("Subject Added Successfully!")

    cur.close()
    con.close()


# VIEW SUBJECTS
def view_subjects():
    con = connect_db()
    cur = con.cursor()

    cur.execute("SELECT * FROM subjects")
    records = cur.fetchall()

    if records:
        for row in records:
            print(row)
    else:
        print("No Subjects Found!")

    cur.close()
    con.close()


# UPDATE SUBJECT
def update_subject():
    con = connect_db()
    cur = con.cursor()

    subject_id = int(input("Enter Subject ID: "))
    name = input("Enter New Subject Name: ")

    query = """
    UPDATE subjects
    SET subject_name = %s
    WHERE subject_id = %s
    """

    cur.execute(query, (name, subject_id))
    con.commit()

    if cur.rowcount > 0:
        print("Subject Updated Successfully!")
    else:
        print("Subject Not Found!")

    cur.close()
    con.close()


# DELETE SUBJECT
def delete_subject():
    con = connect_db()
    cur = con.cursor()

    subject_id = int(input("Enter Subject ID to Delete: "))

    query = "DELETE FROM subjects WHERE subject_id = %s"

    cur.execute(query, (subject_id,))
    con.commit()

    if cur.rowcount > 0:
        print("Subject Deleted Successfully!")
    else:
        print("Subject Not Found!")

    cur.close()
    con.close()
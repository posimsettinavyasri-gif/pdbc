import mysql.connector


def connect_db():
    return mysql.connector.connect(
        host="localhost",
        port=3307,
        user="root",
        password="Navya@123",
        database="student_management"
    )


# ADD STUDENT
def add_student():
    con = connect_db()
    cur = con.cursor()

    roll = int(input("Enter Roll Number: "))
    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    gender = input("Enter Gender: ")
    department = input("Enter Department: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    query = """
    INSERT INTO students
    (roll_no, name, age, gender, department, phone, email)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (roll, name, age, gender, department, phone, email)

    cur.execute(query, values)
    con.commit()

    print("Student Added Successfully!")

    cur.close()
    con.close()


# VIEW STUDENTS
def view_students():
    con = connect_db()
    cur = con.cursor()

    cur.execute("SELECT * FROM students")
    records = cur.fetchall()

    if records:
        for row in records:
            print(row)
    else:
        print("No Students Found!")

    cur.close()
    con.close()


# UPDATE STUDENT
def update_student():
    con = connect_db()
    cur = con.cursor()

    roll = int(input("Enter Roll Number to Update: "))
    name = input("Enter New Student Name: ")
    age = int(input("Enter New Age: "))
    department = input("Enter New Department: ")

    query = """
    UPDATE students
    SET name=%s, age=%s, department=%s
    WHERE roll_no=%s
    """

    values = (name, age, department, roll)

    cur.execute(query, values)
    con.commit()

    if cur.rowcount > 0:
        print("Student Updated Successfully!")
    else:
        print("Student Not Found!")

    cur.close()
    con.close()


# DELETE STUDENT
def delete_student():
    con = connect_db()
    cur = con.cursor()

    roll = int(input("Enter Roll Number to Delete: "))

    query = "DELETE FROM students WHERE roll_no = %s"

    cur.execute(query, (roll,))
    con.commit()

    if cur.rowcount > 0:
        print("Student Deleted Successfully!")
    else:
        print("Student Not Found!")

    cur.close()
    con.close()
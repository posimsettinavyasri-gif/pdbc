import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="Navya@123",
    database="student_management"
)

cur = con.cursor()


cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll_no INT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    gender VARCHAR(10),
    department VARCHAR(50),
    phone VARCHAR(15),
    email VARCHAR(100)
)
""")


cur.execute("""
CREATE TABLE IF NOT EXISTS subjects (
    subject_id INT PRIMARY KEY AUTO_INCREMENT,
    subject_name VARCHAR(100)
)
""")


cur.execute("""
CREATE TABLE IF NOT EXISTS examinations (
    exam_id INT PRIMARY KEY AUTO_INCREMENT,
    exam_name VARCHAR(100),
    exam_date DATE
)
""")


cur.execute("""
CREATE TABLE IF NOT EXISTS marks (
    id INT PRIMARY KEY AUTO_INCREMENT,
    roll_no INT,
    subject_id INT,
    exam_id INT,
    marks_obtained FLOAT,
    max_marks FLOAT,
    FOREIGN KEY (roll_no) REFERENCES students(roll_no),
    FOREIGN KEY (subject_id) REFERENCES subjects(subject_id),
    FOREIGN KEY (exam_id) REFERENCES examinations(exam_id)
)
""")

con.commit()

print("All Tables Created Successfully!")

cur.close()
con.close()
from student import add_student, view_students, update_student, delete_student
from subject import add_subject, view_subjects, update_subject, delete_subject
from examination import add_exam, view_exams, update_exam, delete_exam
from result import add_marks, view_marks, update_marks, delete_marks

while True:

    print("\n======================================")
    print("STUDENT MANAGEMENT AND EXAMINATION SYSTEM")
    print("======================================")

    print("\n1. Student Management")
    print("2. Subject Management")
    print("3. Examination Management")
    print("4. Result Management")
    print("5. Exit")

    choice = int(input("\nEnter Your Choice: "))

    if choice == 1:
        print("\n===== STUDENT MANAGEMENT =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")

        ch = int(input("Enter Your Choice: "))

        if ch == 1:
            add_student()
        elif ch == 2:
            view_students()
        elif ch == 3:
            update_student()
        elif ch == 4:
            delete_student()
        else:
            print("Invalid Choice!")

    elif choice == 2:
        print("\n===== SUBJECT MANAGEMENT =====")
        print("1. Add Subject")
        print("2. View Subjects")
        print("3. Update Subject")
        print("4. Delete Subject")

        ch = int(input("Enter Your Choice: "))

        if ch == 1:
            add_subject()
        elif ch == 2:
            view_subjects()
        elif ch == 3:
            update_subject()
        elif ch == 4:
            delete_subject()
        else:
            print("Invalid Choice!")

    elif choice == 3:
        print("\n===== EXAMINATION MANAGEMENT =====")
        print("1. Add Examination")
        print("2. View Examinations")
        print("3. Update Examination")
        print("4. Delete Examination")

        ch = int(input("Enter Your Choice: "))

        if ch == 1:
            add_exam()
        elif ch == 2:
            view_exams()
        elif ch == 3:
            update_exam()
        elif ch == 4:
            delete_exam()
        else:
            print("Invalid Choice!")

    elif choice == 4:
        print("\n===== RESULT MANAGEMENT =====")
        print("1. Add Marks")
        print("2. View Marks")
        print("3. Update Marks")
        print("4. Delete Marks")

        ch = int(input("Enter Your Choice: "))

        if ch == 1:
            add_marks()
        elif ch == 2:
            view_marks()
        elif ch == 3:
            update_marks()
        elif ch == 4:
            delete_marks()
        else:
            print("Invalid Choice!")

    elif choice == 5:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
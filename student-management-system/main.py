# from students.student import get_student_name
# from students.operation import add_student

# from students import get_student_name, add_student

# name = get_student_name()
# print("Student Name: ", name)

# add_student(name)

from students import (
    create_student,
    add_student,
    display_student,
    search_student,
    delete_student
)

from utils import generate_report

def main():
    while True:
        print("""
              ===============STUDENT MANAGEMENT SYSTEM===========
              1. Add Student
              2. Display Students
              3. Search Student
              4. Delete Student
              5. Generate Student Report
              6. Exit
              ===================================================
              """)
        choice = input("Enter your choice: ")
        
        if choice == "1":
            name = input("Enter student name: ")
            email = input("Enter email: ")
            marks = list(map(int, input("Enter marks separated by spaces: ").split()))
            
            student = create_student(name, email, marks)
            add_student(student)
        
        elif choice == '2':
            display_student()
        elif choice == '3':
            name = input("Enter student name: ")
            student = search_student(name)
            if student:
                print(student)
            else:
                print("Student not found")
        elif choice == '4':
             name = input("Enter student name: ")
             delete_student(name)
        elif choice == '5':
            name = input("Enter student name: ")
            student = search_student(name)
            if student:
                generate_report(student)
            else:
                print("Student not found")
        elif choice == '6':
            print("Thank you for using Student Management System!")
            break
        else:
            print("Invalid choice. Please try again")
    
if __name__ == '__main__':
    main()
            
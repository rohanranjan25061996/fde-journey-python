# from students.student import get_student_name
# from students.operation import add_student

from students import get_student_name, add_student

name = get_student_name()
print("Student Name: ", name)

add_student(name)
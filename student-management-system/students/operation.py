students = []

def add_student(student):
    students.append(student)
    print(f"{student['name']}, added successfully")
    

def display_student():
    if not students:
        print("No Students found")
        return
    for student in students:
        print(student)

def search_student(name):
    for student in students:
        if student['name'].lower() == name.lower():
            return student
    return None

def delete_student(name):
    student = search_student(name)
    if student:
        students.remove(student)
        print("Student deleted successfully")
    else:
        print("Student not found")
# 1. Student name
# 2. Course
# 3. Multiple Subject
# 4. Total Calculate
# 5. Grade Generate
# 6. Student Report
# 7. Average


def calculate_total(*marks):
    return sum(marks)

def calculate_average(*marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)

def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    return "F"

def student_report(**student):
    marks = student['marks']
    
    total = calculate_total(*marks)
    average = calculate_average(*marks)
    grade = get_grade(average)
    
    
    print("\n===============STUDENT REPORT=============")
    print("Name: ", student['name'])
    print("Course: ", student['course'])
    print("Marks: ", marks)
    print("Total: ", total)
    print("Average: ", average)
    print("Grade: ", grade)
    print("============================================")
    
    

student_report(
    name = "Rohan",
    course = "Python",
    marks = [85, 90, 95, 88, 80]
)
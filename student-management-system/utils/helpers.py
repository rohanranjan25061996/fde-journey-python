def calculate_average(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)

def generate_report(student):
    average = calculate_average(student['marks'])
    
    print("\n=============STUDENT REPORT===========")
    print("Name: ", student['name'])
    print("Email: ", student['email'])
    print("Marks: ", student['marks'])
    print("Average: ", round(average, 2))
    print("=========================================")
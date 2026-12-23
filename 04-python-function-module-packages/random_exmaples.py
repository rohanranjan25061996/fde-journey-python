import random

number = random.randint(1, 100)

print(number)

students = ['Rohan', 'Amit', 'Priya', 'Rahul']
selected_student = random.choice(students)
print("Selected student: ", selected_student)

numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(numbers)
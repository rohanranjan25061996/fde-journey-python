def greet():
    print("Hello welcome to FDE Journey")
    
    

# Javascript
# function greet(){
#     console.log("Hello  welcome to FDE Journey");
# }

# greet();

# Python
# def greet():
#     print("Hello welcome to FDE Journey")

# def greet(name):
#     print(f"Hello, {name} !, Welcome to FDE Journey")


# greet("Rohan")    
# greet("Amit")   
# greet("Priya")   

# function greet(name){
#     console.log("Hello", name)
# }

# greet("Rohan")    
# greet("Amit")   
# greet("Priya")

# def calculate_sum(a, b):
#     result = a + b
#     print("Sum :", result)

# calculate_sum(10, 20)
# calculate_sum(100, 20)

# def calculate_sum(a, b):
#     return a + b

# result = calculate_sum(10, 20)
# print("Result: ", result)

# def calculate_sum(a, b):
#     print(a + b)

# result = calculate_sum(10, 20)
# print("Result: ", result)

# def greet(name = "Guest"):
#     print(f"Hello, {name}")


# greet()
# greet("Rohan")

# function greet(name = "Guest"){
#     console.log("Hello", name);
# }

# def dsiplay_student(name, age, course):
#     print(name, age, course)

# dsiplay_student("Rohan", 30, "Python")

# def dsiplay_student(name, age, course):
#     print(name, age, course)
    
# dsiplay_student(
#     course = "Python",
#     name = "Rohan",
#     age = 30
# )

# def greet():
#     message = "Hello from python"
#     print(message)

# greet()

# channel_name = "FDE Journey"

# def display_channel():
#     print(channel_name)
    
# display_channel()
# print(channel_name)

# counter = 0
# def increment():
#     global counter
#     counter += 1

# increment()
# increment()
# increment()

# print(counter)

"*ARGS"

# def calculate_total(*args):
#     print(args)


# calculate_total(80, 90, 60)
# calculate_total(10, 20, 30, 40, 50)


# def calculate_total(*args):
#     return sum(args)


# print(calculate_total(80, 90, 60))
# print(calculate_total(10, 20, 30, 40, 50))

# ...args

# function calculateTotal(...args){
#     return args.reduce((total, mark) => total + marks, 0)
# }

"**KWARGS"

# def student_profile(**kwargs):
#     print(kwargs)

# student_profile(
#     name = "Rohan",
#     age = 30,
#     course = "Python",
#     city = "Patna"
# )

# def student_profile(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")

# student_profile(
#     name = "Rohan",
#     age = 30,
#     course = "Python",
#     city = "Patna"
# )

# function studentProfile(details){
#     Object.entries(details).forEach(([key, value]) =>{
#         console.log(key, value)
#     })
# }

# student_profile(
#     {
#         name = "Rohan",
#             age = 30,
#             course = "Python",
#             city = "Patna"
#     }
# )

# LAMBDA FUNCTIONS

# def square(number):
#     return number * number

# print(square(5))

# lambda

# squareLambda = lambda number: number * number
# print(squareLambda(5))

# lambda arguments: experssion

# add = lambda a, b: a + b
# print(add(10, 20))

# Javascripts
# const square = (number) => number * number
# console.log(square(5))


students = [
    {"name": "Rohan", "marks": 85},
    {"name": "Amit", "marks": 95},
    {"name": "Priya", "marks": 78},
]

students.sort(key = lambda student: student["marks"])
# print(students)


# HIGER ORDER FUNCTIONS

def greet():
    print("Hello, from FDE Journey")

def execute_function(function):
    function()

execute_function(greet)


def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def opertaion(function, a, b):
    return function(a, b)

print(opertaion(add, 10, 20))
print(opertaion(subtract, 30, 50))






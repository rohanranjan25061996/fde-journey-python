def greet(name):
    return f"Hello, {name}"

message = greet("Rohan")
print(message)

def greet_default(name = "Developer"):
    return f"Hello, {name}"

print (greet())
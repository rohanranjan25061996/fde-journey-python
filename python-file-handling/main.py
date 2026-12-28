# file = open("filename.txt", 'mode')

# file = open('notes.txt', 'w')
# file.write("Welcome to FDE Joureny")
# file.close()

# file = open("notes.txt", 'r')
# content = file.read()
# print(content)
# file.close()

# file = open('notes.txt', 'w')
# file.write("Learning Python file handling")
# file.close()

# file = open('notes.txt', 'a')
# file.write(" Learning Python Modules")
# file.close()

# file = open('new_notes.txt', 'x')
# file.write("\nMy First Note")
# file.close()

# file = open('notes.txt', 'r')
# first_line = file.readline()
# second_line = file.readline()
# print(first_line)
# print(second_line)
# file.close()

# file = open('notes.txt', 'r')
# lines = file.readlines()
# print(lines)
# file.close()

# notes = [
#     'Learn Python\n',
#     'Build Real Projects\n',
#     'Become an FDE\n'
# ]

# file = open('notes.txt', 'w')
# file.writelines(notes)
# file.close()

with open('notes.txt', 'r') as file:
    content = file.read()
    print(content)

with open('notes.txt', 'a') as file:
    file.write("\nLearning file handling")
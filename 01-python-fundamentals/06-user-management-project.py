# 1. user add
# 2. all user display
# 3. user  search
# 4. user delete

# 1. Add a User

users = []

def add_user():
    name = input("Enter user name: ")
    email = input("Enter user mail id: ")
    age = int(input("Enter user age: "))
    
    user = {
        "id": len(users) + 1,
        "name": name,
        "email": email,
        "age": age
    }
    
    users.append(user)
    print(f"\nUser {name} added successfully!")

def display_users():
    if not users:
        print("\n No users found.")
        return
    print("\n --- All User ---")
    
    for user in users:
        print(f"""
              ID: {user['id']})
              Name: {user['name']}
              Email: {user['email']}
              Age: {user['age']}
              """)

def search_user():
    search_name = input("Enter name to search").strip().lower()
    for user in users:
        if user['name'].lower() == search_name:
            print("\nUser found")
            print(user)
            return
    print("\n User not found")

def delete_user():
    user_id = int(input("Enter user ID to delete: "))
    for user in users:
        if user['id'] == user_id:
            users.remove(user)
            print("\nUser deleted successfully!")
            return
    print("\nUser not found")
    
def main():
    while True:
        print("""
              ======================
              USER MANAGEMENT SYSTEM
              =====================
              1. Add User
              2. Display Users
              3. Search User
              4. Delete User
              5. Exit""")
        
        choice = input("Choose an option: ")
        if choice == "1":
            add_user()
        elif choice == "2":
            display_users()
        elif choice == "3":
            search_user()
        elif choice == "4":
            delete_user()
        elif choice == "5":
            print("\nThank you for using the application!")
            break
        else:
            print("\nInvalid option. Please try again")

if __name__ == "__main__":
    main()
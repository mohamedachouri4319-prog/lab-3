
# Exercise 03: Identity and Access Management (IAM)

# 1. Define roles and permissions
roles = {
    "Student": [
        "view_courses",
        "submit_assignment"
    ],

    "Teacher": [
        "view_courses",
        "view_grades",
        "edit_grades"
    ],

    "Administrator": [
        "view_courses",
        "submit_assignment",
        "view_grades",
        "edit_grades",
        "manage_users"
    ]
}

# 2. Create users dictionary
users = {
    "U001": {
        "name": "Alice",
        "role": "Student",
        "department": "Medicine",
        "status": "Active"
    },

    "U002": {
        "name": "Bob",
        "role": "Teacher",
        "department": "Computer Science",
        "status": "Active"
    },

    "U003": {
        "name": "Charlie",
        "role": "Administrator",
        "department": "Administration",
        "status": "Active"
    },

    "U004": {
        "name": "David",
        "role": "Student",
        "department": "Medicine",
        "status": "Active"
    }
}

# 3. Create audit log
audit_log = []


# Function to create a user
def create_user():

    user_id = input("Enter user ID: ")

    if user_id in users:
        print("Error: This ID already exists.")
        return

    name = input("Enter user name: ")
    role = input("Enter role (Student/Teacher/Administrator): ")

    if role not in roles:
        print("Invalid role.")
        return

    department = input("Enter department: ")

    users[user_id] = {
        "name": name,
        "role": role,
        "department": department,
        "status": "Active"
    }

    audit_log.append(f"User {name} created.")

    print("User created successfully!")


# Function to assign or change a role
def change_role():

    user_id = input("Enter user ID: ")

    if user_id not in users:
        print("User not found.")
        return

    new_role = input("Enter new role: ")

    if new_role not in roles:
        print("Invalid role.")
        return

    users[user_id]["role"] = new_role

    audit_log.append(
        f"Role of {users[user_id]['name']} changed to {new_role}."
    )

    print("Role updated successfully!")


# Function to display user permissions
def display_permissions():

    user_id = input("Enter user ID: ")

    if user_id not in users:
        print("User not found.")
        return

    user = users[user_id]

    print("\nName:", user["name"])
    print("Role:", user["role"])
    print("Status:", user["status"])

    if user["status"] == "Inactive":
        print("Access denied: Account is deactivated.")
        return

    print("Permissions:")

    for permission in roles[user["role"]]:
        print("-", permission)


# Function to update user information
def update_user():

    user_id = input("Enter user ID: ")

    if user_id not in users:
        print("User not found.")
        return

    new_department = input("Enter new department: ")
    new_status = input("Enter status (Active/Inactive): ")

    if new_status not in ["Active", "Inactive"]:
        print("Invalid status.")
        return

    users[user_id]["department"] = new_department
    users[user_id]["status"] = new_status

    audit_log.append(
        f"Information updated for {users[user_id]['name']}."
    )

    print("User information updated successfully!")


# Function to deactivate an account
def deactivate_account():

    user_id = input("Enter user ID: ")

    if user_id not in users:
        print("User not found.")
        return

    users[user_id]["status"] = "Inactive"

    audit_log.append(
        f"Account of {users[user_id]['name']} deactivated."
    )

    print("Account deactivated successfully!")


# Function to display audit log
def display_audit_log():

    print("\n===== AUDIT LOG =====")

    if not audit_log:
        print("No operations recorded.")
        return

    for operation in audit_log:
        print("-", operation)


# 4. Main menu
while True:

    print("\n===== IAM MANAGEMENT SYSTEM =====")
    print("1. Create a user")
    print("2. Assign or change a role")
    print("3. Display user permissions")
    print("4. Update user information")
    print("5. Deactivate an account")
    print("6. Display audit log")
    print("0. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        create_user()

    elif choice == "2":
        change_role()

    elif choice == "3":
        display_permissions()

    elif choice == "4":
        update_user()

    elif choice == "5":
        deactivate_account()

    elif choice == "6":
        display_audit_log()

    elif choice == "0":
        print("Exiting IAM system. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")

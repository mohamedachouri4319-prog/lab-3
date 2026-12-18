
# Part B: Role-Based Access Control (RBAC)

# 1. Define roles and their permissions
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

# 2. Assign roles to users
users = {
    "Alice": "Student",
    "Bob": "Teacher",
    "Charlie": "Administrator"
}

# 3. Function to check access
def check_rbac_access(user, permission):

    if user not in users:
        return False

    user_role = users[user]

    if permission in roles[user_role]:
        return True

    return False

# 4. Test access
print("Can Student edit grades?",
      check_rbac_access("Alice", "edit_grades"))

print("Can Teacher view grades?",
      check_rbac_access("Bob", "view_grades"))

print("Can Administrator manage users?",
      check_rbac_access("Charlie", "manage_users"))

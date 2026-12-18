
# Part C: Attribute-Based Access Control (ABAC)

# 1. Define users and their attributes
users = {
    "Alice": {
        "role": "Teacher",
        "department": "Computer Science"
    },

    "Bob": {
        "role": "Teacher",
        "department": "Medicine"
    },

    "Charlie": {
        "role": "Student",
        "department": "Computer Science"
    }
}

# 2. Define ABAC access policy
def check_abac_access(user, access_time):

    if user not in users:
        return False

    attributes = users[user]

    # Check role
    if attributes["role"] != "Teacher":
        return False

    # Check department
    if attributes["department"] != "Computer Science":
        return False

    # Check permitted time
    if not ("09:00" <= access_time <= "17:00"):
        return False

    return True

# 3. Test access
print("Alice access at 10:00:",
      check_abac_access("Alice", "10:00"))

print("Bob access at 10:00:",
      check_abac_access("Bob", "10:00"))

print("Alice access at 18:00:",
      check_abac_access("Alice", "18:00"))

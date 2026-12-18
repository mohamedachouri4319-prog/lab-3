
# Part C: Mandatory Access Control (MAC)

# 1. Define security levels
security_levels = {
    "Public": 1,
    "Confidential": 2,
    "Restricted": 3
}

# 2. Assign clearance levels to users
users = {
    "Alice": "Public",
    "Bob": "Confidential",
    "Charlie": "Restricted"
}

# 3. Classify resources
resources = {
    "courses.txt": "Public",
    "grades.txt": "Confidential",
    "exam.txt": "Restricted"
}

# 4. Function to check MAC access
def check_mac_access(user, resource):

    if user not in users or resource not in resources:
        return False

    user_level = security_levels[users[user]]
    resource_level = security_levels[resources[resource]]

    return user_level >= resource_level

# 5. Test access
print("Alice can access courses:",
      check_mac_access("Alice", "courses.txt"))

print("Alice can access grades:",
      check_mac_access("Alice", "grades.txt"))

print("Bob can access grades:",
      check_mac_access("Bob", "grades.txt"))

print("Charlie can access exam:",
      check_mac_access("Charlie", "exam.txt"))

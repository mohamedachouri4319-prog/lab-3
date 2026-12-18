
# Part A: Discretionary Access Control (DAC)

# 1. Create users
users = ["Alice", "Bob", "Charlie"]

# 2. Create resource and assign its owner
resource = "grades.txt"
owner = "Alice"

# Store permissions
permissions = {
    resource: {}
}

# 3. Function to grant access
def grant_access(owner_name, resource, user, permission):

    if owner_name != owner:
        print("Access denied: Only the owner can grant permissions.")
        return

    if permission not in ["read", "write"]:
        print("Invalid permission.")
        return

    if user not in users:
        print("Unknown user.")
        return

    permissions[resource][user] = permission
    print(user, "has been granted", permission, "permission.")

# 4. Function to check access
def check_dac_access(user, resource, permission):

    if user == owner:
        return True

    user_permission = permissions.get(resource, {}).get(user)

    if user_permission == permission:
        return True

    return False

# 5. Test before granting permission
print("Before granting permission:")
print("Bob can read:", check_dac_access("Bob", resource, "read"))

# Grant permission to Bob
grant_access("Alice", resource, "Bob","read")

# Test after granting permission
print("\nAfter granting permission:")
print("Bob can read:", check_dac_access("Bob", resource, "read"))
print("Charlie can read:", check_dac_access("Charlie", resource, "read"))

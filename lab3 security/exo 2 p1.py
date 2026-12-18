
import hashlib
import secrets
import hmac

# 1. Original password
original_password = "seclab03"

# 2. Generate random salt
salt = secrets.token_bytes(16)

# 3. Generate password hash
stored_hash = hashlib.pbkdf2_hmac(
    "sha256",
    original_password.encode(),
    salt,
    600000
)

# Store only salt and hash
stored_salt = salt

# Delete original password variable
del original_password

# 4. Ask user to enter password
print("===== LOGIN SYSTEM =====")

entered_password = input("Enter your password: ")

# 5. Hash the entered password
new_hash = hashlib.pbkdf2_hmac(
    "sha256",
    entered_password.encode(),
    stored_salt,
    600000
)

# 6. Compare hashes
if hmac.compare_digest(new_hash, stored_hash):
    print("\nLogin successful!")
    print("Welcome to the university platform.")
else:
    print("\nIncorrect password!")
    print("Access denied.")


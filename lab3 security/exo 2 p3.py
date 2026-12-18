
import hashlib
import secrets
import hmac

# 1. Original password
original_password = "seclab03"

# 2. Generate salt and password hash
salt = secrets.token_bytes(16)

stored_hash = hashlib.pbkdf2_hmac(
    "sha256",
    original_password.encode(),
    salt,
    600000
)

del original_password

# 3. Generate OTP
otp = str(secrets.randbelow(900000) + 100000)

print("===== MULTI-FACTOR AUTHENTICATION =====")

# 4. Ask for password
entered_password = input("Enter your password: ")

# Hash entered password
new_hash = hashlib.pbkdf2_hmac(
    "sha256",
    entered_password.encode(),
    salt,
    600000
)

# 5. Verify password
if hmac.compare_digest(new_hash, stored_hash):

    print("\nPassword verified successfully!")

    # 6. Display OTP
    print("\nYour OTP code is:", otp)

    entered_otp = input("Enter your OTP code: ")

    # 7. Verify OTP
    if hmac.compare_digest(entered_otp, otp):
        print("\nOTP verified successfully!")
        print("Access granted!")
        print("Welcome to the university platform.")

        # OTP can no longer be reused
        otp = None

    else:
        print("\nIncorrect OTP!")
        print("Access denied.")

else:
    print("\nIncorrect password!")
    print("Access denied.")

print("\n===== END OF PROGRAM =====")

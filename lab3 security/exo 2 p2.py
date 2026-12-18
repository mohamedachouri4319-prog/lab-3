
# Part B: One-Time Password (OTP) Simulation

import secrets
import hmac

otp = str(secrets.randbelow(900000) + 100000)
used = False

print("Your OTP code is:", otp)

def verify_otp(code):

    global used

    if used:
        return False

    if hmac.compare_digest(code, otp):
        used = True
        return True

    return False

# Maximum three attempts
for i in range(3):

    entered_code = input("Enter OTP: ")

    if verify_otp(entered_code):
        print("OTP verified successfully!")

        # Test second use
        print("Can OTP be reused?", verify_otp(entered_code))
        break

    else:
        print("Incorrect or already used OTP!")

else:
    print("Maximum attempts reached. Access denied.")

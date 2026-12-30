
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)


password = "ResumeAI@123"

# Generate two hashes for the same password
hash1 = generate_password_hash(password)
hash2 = generate_password_hash(password)


print("PASSWORD HASHING PRACTICE")

print("\nFirst Hash:")
print(hash1)

print("\nSecond Hash:")
print(hash2)


# Check whether both hashes are different
print("\nAre the hashes different?")
print(hash1 != hash2)


# Verify the correct password
print("\nCorrect Password Verification:")
print(check_password_hash(hash1, password))


# Verify an incorrect password
print("\nIncorrect Password Verification:")
print(check_password_hash(hash1, "WrongPassword"))


# Verify the second hash
print("\nSecond Hash Verification:")
print(check_password_hash(hash2, password))

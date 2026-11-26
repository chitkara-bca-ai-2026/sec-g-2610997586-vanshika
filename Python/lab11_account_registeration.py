username = input("Enter your username: ")
password = input("Enter your password: ")

if len(password) >= 8:
    has_min_length = True
    length_status = "[PASS]"
else:
    has_min_length = False
    length_status = "[FAIL]"

has_digit = False
has_upper = False

for char in password:
    if char.isdigit():
        has_digit = True
    if char.isupper():
        has_upper = True

if has_digit:
    digit_status = "[PASS]"
else:
    digit_status = "[FAIL]"

if has_upper:
    upper_status = "[PASS]"
else:
    upper_status = "[FAIL]"

masked_password = "*" * len(password)

# Print the formatted report
print("========================================")
print("PASSWORD VALIDATION REPORT")
print("========================================")
print("Username:", username)
print("Password:", masked_password)
print()
print("--- Validation Rules ---")
print(length_status, "Minimum 8 characters (" + str(len(password)) + " characters)")
print(digit_status, "At least one digit")
print(upper_status, "At least one uppercase letter")
print()
print("--- Result ---")

if has_min_length and has_digit and has_upper:
    print("Password is VALID!")
    print("Account created successfully for " + username + "!")
else:
    print("Password is INVALID!")

print("========================================")
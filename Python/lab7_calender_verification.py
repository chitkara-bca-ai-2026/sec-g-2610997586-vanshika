import sys

print("==============================")
print("CALENDAR VERIFICATION SYSTEM")
print("==============================")

# 1. Take input from the user
year = int(input("Enter year: "))

# 2. Validate the input
if year <= 0:
    print("Error: Please enter a positive integer greater than 0.")
    sys.exit()

# 3. Check leap year rules using if-else
if year % 100 == 0:
    if year % 400 == 0:
        is_leap = True
        reason = "Century year divisible by 400"
    else:
        is_leap = False
        reason = "Century year not divisible by 400"
else:
    if year % 4 == 0:
        is_leap = True
        reason = "Divisible by 4 and not a century year"
    else:
        is_leap = False
        reason = "Not divisible by 4"

# 4. Determine calendar details
if is_leap:
    status = "LEAP YEAR"
    days_in_year = 366
    days_in_feb = 29
else:
    status = "COMMON YEAR"
    days_in_year = 365
    days_in_feb = 28

# 5. Display the results clearly
print(f"\nYear: {year}")
print(f"Status: {status}")
print(f"Days in Year: {days_in_year} days")
print(f"Days in February: {days_in_feb} days")
print(f"Reason: {reason}")
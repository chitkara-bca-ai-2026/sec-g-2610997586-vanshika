import sys

print("========================================")
print("        SCHOOL RESULT PROCESSING        ")
print("========================================")

# 1. Accept student details
student_name = input("Enter Student Name : ")
roll_number = input("Enter Roll Number  : ")

print("\n--- Enter Marks for 5 Subjects (0-100) ---")

total_marks = 0.0
has_failed = False

# 2. Input marks for 5 subjects using a loop
for i in range(1, 6):
    marks = float(input(f"Enter marks for Subject {i}: "))
    
    # Validate each mark
    if marks < 0 or marks > 100:
        print("Error: Marks must be between 0 and 100. Exiting...")
        sys.exit()
        
    # Check passing status
    if marks < 40:
        has_failed = True
        
    total_marks += marks

# 3. Calculate total and percentage
percentage = (total_marks / 500) * 100

# 4. Assign Grade & Remark using if-elif-else
if has_failed:
    result = "FAIL"
    grade = "F"
    remark = "Failed in one or more subjects"
else:
    result = "PASS"
    if percentage >= 90:
        grade = "A+"
        remark = "Outstanding"
    elif percentage >= 80:
        grade = "A"
        remark = "Excellent"
    elif percentage >= 70:
        grade = "B"
        remark = "Very Good"
    elif percentage >= 60:
        grade = "C"
        remark = "Good"
    elif percentage >= 50:
        grade = "D"
        remark = "Satisfactory"
    elif percentage >= 40:
        grade = "E"
        remark = "Pass"
    else:
        result = "FAIL"
        grade = "F"
        remark = "Fail"

# 5. Display a formatted Report Card
print("\n========================================")
print("          STUDENT REPORT CARD           ")
print("========================================")
print(f"Student Name : {student_name}")
print(f"Roll Number  : {roll_number}")
print("----------------------------------------")
print(f"Total Marks  : {total_marks:.1f} / 500.0")
print(f"Percentage   : {percentage:.2f}%")
print(f"Result       : {result}")
print(f"Grade        : {grade}")
print(f"Remarks      : {remark}")
print("========================================")
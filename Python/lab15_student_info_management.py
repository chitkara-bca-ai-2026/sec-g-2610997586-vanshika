students = {
    "101": {
        "Name": "Aman",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [85, 90, 78]
    },
    "102": {
        "Name": "Riya",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [92, 88, 95]
    },
    "103": {
        "Name": "Karan",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [74, 80, 82]
    }
}

print("==========================================")
print("   STUDENT INFORMATION MANAGEMENT SYSTEM")
print("==========================================")

while True:
    print("\nSelect an operation:")
    print("1. View All Students")
    print("2. Search Student by Roll Number")
    print("3. Register New Student")
    print("4. Update Student Details")
    print("5. View Academic Performance")
    print("6. Delete Student Record")
    print("7. Exit")

    choice = input("\nEnter your choice (1-7): ")

    if choice == "1":
        print("\n--- Enrolled Student Records ---")
        for roll, details in students.items():
            print("Roll No:", roll, "| Name:", details["Name"], "| Branch:", details["Branch"])
            print("| Sem:", details["Semester"], "| Marks:", details["Marks"])
        print("Total Enrolled Students:", len(students))

    elif choice == "2":
        roll = input("Enter Roll Number to search: ")
        student = students.get(roll)

        if student != None:
            print("\n[FOUND] Record for Roll No", roll + ":")
            print("Name     :", student["Name"])
            print("Branch   :", student["Branch"])
            print("Semester :", student["Semester"])
            print("Marks    :", student["Marks"])
        else:
            print("\n[ERROR] Student not found.")

    elif choice == "3":
        print("\n--- Register New Student ---")
        roll = input("Enter Roll Number: ")

        if roll in students:
            print("[ERROR] Roll Number already exists!")
        else:
            name = input("Enter Student Name: ")
            branch = input("Enter Branch (e.g. BCA AI): ")
            semester = input("Enter Semester: ")

            print("Enter marks obtained in 3 subjects:")
            m1 = int(input("Subject 1: "))
            m2 = int(input("Subject 2: "))
            m3 = int(input("Subject 3: "))

            students[roll] = {
                "Name": name,
                "Branch": branch,
                "Semester": semester,
                "Marks": [m1, m2, m3]
            }
            print("\n[SUCCESS] Student '" + name + "' (Roll No: " + roll + ") registered successfully.")

    elif choice == "4":
        print("\n--- Update Student Details ---")
        roll = input("Enter Roll Number to update: ")

        if roll in students:
            new_name = input("Enter new Name: ")
            new_branch = input("Enter new Branch: ")
            new_semester = input("Enter new Semester: ")

            students[roll]["Name"] = new_name
            students[roll]["Branch"] = new_branch
            students[roll]["Semester"] = new_semester

            print("\n[SUCCESS] Student details updated.")
        else:
            print("\n[ERROR] Student not found.")

    elif choice == "5":
        print("\n--- Academic Performance ---")
        roll = input("Enter Roll Number: ")
        student = students.get(roll)

        if student != None:
            marks = student["Marks"]
            total = marks[0] + marks[1] + marks[2]
            percentage = total / 3

            if marks[0] >= 40 and marks[1] >= 40 and marks[2] >= 40:
                result = "Pass"
            else:
                result = "Fail"

            print("\nName        :", student["Name"])
            print("Total Marks :", total)
            print("Percentage  :", round(percentage, 2), "%")
            print("Result      :", result)
        else:
            print("\n[ERROR] Student not found.")

    elif choice == "6":
        print("\n--- Delete Student Record ---")
        roll = input("Enter Roll Number to delete: ")

        removed_student = students.pop(roll, None)

        if removed_student != None:
            print("\n[SUCCESS] Student record deleted.")
        else:
            print("\n[ERROR] Student not found.")

    elif choice == "7":
        print("\nExiting program. Goodbye!")
        break

    else:
        print("\n[ERROR] Invalid choice! Please enter a number between 1 and 7.")
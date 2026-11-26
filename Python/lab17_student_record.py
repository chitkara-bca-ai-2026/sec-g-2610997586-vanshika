
def calculate_results(marks):
    total = sum(marks)
    average = total / 3
    return total, average

def display_student(roll, student):
    name = student["name"]
    marks = student["marks"]
    total, average = calculate_results(marks)
    print(
        f"Roll No: {roll} | Name: {name} | Marks: {marks} | Total: {total} |"
        f" Average: {round(average, 2)}%"
    )

def add_student(records, roll, name, marks):
    if roll in records:
        print("Error: Roll number already exists!")
    else:
        records[roll] = {"name": name, "marks": marks}
        print(f"Success: Student {name} added!")

students = {
    "101": {"name": "Aman", "marks":{}},
    "102": {"name": "Diya", "marks":{}},
    "103": {"name": "Karan", "marks":{}},
}

print("STUDENT RECORDS MANAGEMENT SYSTEM")

while True:
    print("\nSelect an operation:")
    print("1. Display All Students")
    print("2. Add New Student")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice (1-4): ")

    if choice == "1":
        print("\n--- All Student Records ---")
        for roll, student in students.items():
            display_student(roll, student)
        print("Total Students:", len(students))

    elif choice == "2":
        print("\n--- Add New Student ---")
        roll = input("Enter roll number: ")
        name = input("Enter student name: ")

        m1 = int(input("Enter marks for Subject 1: "))
        m2 = int(input("Enter marks for Subject 2: "))
        m3 = int(input("Enter marks for Subject 3: "))
        marks_list = [m1, m2, m3]

        add_student(students, roll, name, marks_list)

    elif choice == "3":
        print("\n--- Search Student ---")
        roll = input("Enter roll number to search: ")
        student = students.get(roll)

        if student != None:
            display_student(roll, student)
        else:
            print("Error: Student not found.")

    elif choice == "4":
        print("Thank you for using the Student Records System. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")
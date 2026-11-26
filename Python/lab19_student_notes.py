import os


def write_notes(filename, content):

    with open(filename, "w") as file:
        file.write(content)
    print("[SUCCESS] Notes successfully saved to '" + filename + "'.")


def read_notes(filename):

    if os.path.exists(filename):
        with open(filename, "r") as file:
            data = file.read()
        return data
    else:
        return "No notes file exists yet."


file_name = "notes.txt"

print("----------------------------------------")
print("     STUDENT NOTES MANAGEMENT SYSTEM")
print("----------------------------------------")


while True:
    print("\nSelect an operation:")
    print("1. Write / Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        text = input("Enter notes to save: ")
        write_notes(file_name, text)

    elif choice == "2":
        print("\n--- Notes Content (" + file_name + ") ---")
        notes = read_notes(file_name)
        print(notes)

    elif choice == "3":
        print("Thank you for using the Notes Management System. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
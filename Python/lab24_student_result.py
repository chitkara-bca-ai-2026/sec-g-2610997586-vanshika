import os

filename = "student_marks.txt"

if not os.path.exists(filename):
  file = open(filename, "w")
  file.write("Aman,85\n")
  file.write("Riya,92\n")
  file.write("Karan,78\n")
  file.close()


def store_student(filename, name, marks):
  file = open(filename, "a")
  file.write(name + "," + str(marks) + "\n")
  file.close()
  print("[SUCCESS] Record for '" + name + "' stored successfully.")


def display_and_calculate_average(filename):
  if not os.path.exists(filename):
    print("File not found!")
    return

  marks_list = []
  count = 1

  print("\n---------------------------------------------")
  print("STUDENT MARKS LEDGER")
  print("---------------------------------------------")
  print("No.  |  Student Name  |  Marks Obtained")
  print("---------------------------------------------")

  file = open(filename, "r")
  for line in file:
    line = line.strip()
    if line != "":
      parts = line.split(",")
      name = parts
      marks = int(parts)

      marks_list.append(marks)
      print(count, "   | ", name, "         | ", marks)
      count = count + 1
  file.close()

  print("---------------------------------------------")

  total_marks = sum(marks_list)
  average = total_marks / len(marks_list)

  print("Total Students :", len(marks_list))
  print("Total Marks    :", total_marks)
  print(f"Class Average  : {average:.2f}")
  print("---------------------------------------------")


print("=== STUDENT MARKS FILE HANDLING TOOL ===")

while True:
  print("\nSelect an operation:")
  print("1. Display Records & Class Average")
  print("2. Add & Store Student Marks")
  print("3. Exit")

  choice = input("\nEnter choice (1-3): ")

  if choice == "1":
    display_and_calculate_average(filename)

  elif choice == "2":
    name = input("Enter Student Name: ")
    marks = int(input("Enter Marks (0-100): "))

    if marks >= 0 and marks <= 100:
      store_student(filename, name, marks)
    else:
      print("Marks must be between 0 and 100!")

  elif choice == "3":
    print("Thank you for using Student Marks Tool. Goodbye!")
    break

  else:
    print("Invalid choice! Please enter 1, 2, or 3.")
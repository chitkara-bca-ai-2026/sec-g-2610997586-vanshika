import os

filename = "document.txt"

if not os.path.exists(filename):
    file = open(filename, "w")
    file.write("Artificial Intelligence is transforming modern industries.\n")
    file.write(
        "Python provides powerful libraries for text processing and data"
        " analysis.\n"
    )
    file.write(
        "Developers use file handling to store and retrieve persistent"
        " records.\n"
    )
    file.write(
        "Modular programming ensures code is clean, reusable, and easy to"
        " maintain."
    )
    file.close()


def get_document_statistics(filename):
    if not os.path.exists(filename):
        print("Error: File not found!")
        return 0, 0, 0

    file = open(filename, "r")
    lines = file.readlines()
    file.close()

    line_count = len(lines)
    word_count = 0
    char_count = 0


    for line in lines:
        words = line.split()  
        word_count = word_count + len(words)
        char_count = char_count + len(line)

    return line_count, word_count, char_count


def display_document(filename):
    if not os.path.exists(filename):
        print("Error: File not found!")
        return

    print("--- Document Preview (" + filename + ") ---")
    file = open(filename, "r")
    lines = file.readlines()
    file.close()

    line_number = 1
    for line in lines:
        clean_line = line.strip()  # Removes extra newline spacing
        print(str(line_number) + " | " + clean_line)
        line_number = line_number + 1

print("========================================")
print("      DOCUMENT STATISTICS ANALYZER")
print("========================================")

while True:
    print("\nSelect an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        lines, words, chars = get_document_statistics(filename)
        print("------------ DOCUMENT REPORT -----------")
        print("Target File      :", filename)
        print("Total Lines      :", lines)
        print("Total Words      :", words)
        print("Total Characters :", chars)
        print("----------------------------------------")

    elif choice == "2":
        display_document(filename)

    elif choice == "3":
        print("Thank you for using Document Statistics Analyzer. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1, 2, or 3.")
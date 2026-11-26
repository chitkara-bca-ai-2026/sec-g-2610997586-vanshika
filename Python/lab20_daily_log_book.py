
def setup_file(filename):
    file = open(filename, 'a')
    file.close()

    file = open(filename, 'r')
    content = file.read()
    file.close()

    if content == "":
        with open(filename, 'w') as file:
            file.write("09:00 AM - System server startup verified.\n")
            file.write("10:30 AM - Morning attendance synchronized.\n")


def append_entry(filename, entry):
    with open(filename, 'a') as file:
        file.write(entry + '\n')
    print("[SUCCESS] New entry logged to '" + filename + "'.")


def display_log(filename):
    print("\n--------------- DAILY LOG BOOK ---------------")
    
    with open(filename, 'r') as file:
        lines = file.readlines()

    count = 0
    for line in lines:
        count = count + 1
    
        if count < 10:
            number = "0" + str(count)
        else:
            number = str(count)
            
        print("[" + number + "] " + line.strip())

    print("----------------------------------------------")
    print("Total Logged Entries:", count)


filename = "daily_log.txt"
setup_file(filename)

print("===================================")
print("       OFFICE DAILY LOG BOOK       ")
print("===================================")

while True:
    print("\nSelect an operation:")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        entry = input("Enter log entry: ")
        append_entry(filename, entry)
        
    elif choice == "2":
        display_log(filename)
        
    elif choice == "3":
        print("Thank you for using the Daily Log Book. Goodbye!")
        break
        
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
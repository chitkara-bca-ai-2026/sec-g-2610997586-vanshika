
file = open("report.txt", "w")
file.write("Annual Technology and AI Progress Report.\n")
file.write("The adoption of Artificial Intelligence accelerated across business units.\n")
file.write("AI algorithms improved diagnostic accuracy in healthcare operations.\n")
file.write("Data engineering pipelines were upgraded to support real-time data streaming.\n")
file.write("The company plans further investments in AI research and machine learning.\n")
file.close()

def search_keyword(filename, keyword):
    print("--- Search Results for '" + keyword + "' ---")
    total_count = 0
    
    file = open(filename, "r")
    
    for line_num, line in enumerate(file, start=1):
        clean_line = line.strip() 
        

        if keyword.lower() in clean_line.lower():
            matches = clean_line.lower().count(keyword.lower())
            total_count = total_count + matches
            

            if matches == 1:
                word = "match"
            else:
                word = "matches"
                
            print(f"Line {line_num} ({matches} {word}): {clean_line}")
            
    file.close()
    print(f"\n[FOUND] Total occurrences of '{keyword}': {total_count}")

def display_document(filename):
    print(f"--- Full Report Document ({filename}) ---")
    
    file = open(filename, "r")
    for line_num, line in enumerate(file, start=1):
        print(f"{line_num} | {line.strip()}")
    file.close()

filename = "report.txt"

print("========================================")
print("       KEYWORD SEARCH UTILITY")
print("========================================")

while True:
    print("\nSelect an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")
    
    choice = input("\nEnter choice (1-3): ")
    
    if choice == "1":
        word_to_find = input("Enter keyword to search: ")
        search_keyword(filename, word_to_find)
        
    elif choice == "2":
        display_document(filename)
        
    elif choice == "3":
        print("Thank you for using Keyword Search Utility. Goodbye!")
        break
        
    else:
        print("Invalid choice! Please enter 1, 2, or 3.")
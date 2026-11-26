print("=========================================")
print("          TEXT PROCESSING TOOL           ")
print("=========================================")

# 1. Accept a sentence from the user
sentence = input("Enter a sentence: ")

print("\n--- Processing Results ---")

# 2. Display a character at a specific position using string indexing
pos = int(input("Enter position for indexing: "))
print(f"Character at position {pos}   : '{sentence[pos]}'")

# 3. Extract a portion of the sentence using string slicing
start_idx = int(input("Enter start index for slicing : "))
end_idx = int(input("Enter end index for slicing   : "))
print(f"Sliced string [{start_idx}:{end_idx}]         : '{sentence[start_idx:end_idx]}'")

# 4. Convert the sentence into uppercase
print(f"Uppercase                   : {sentence.upper()}")

# 5. Convert the sentence into lowercase
print(f"Lowercase                   : {sentence.lower()}")

# 6. Replace a specified word with another word
old_word = input("Enter word to replace       : ")
new_word = input("Enter replacement word      : ")
print(f"After replace               : {sentence.replace(old_word, new_word)}")

# 7. Find and display the length of the sentence
print(f"Length of sentence          : {len(sentence)}")

print("=========================================")
print("Analysis Complete!")
print("=========================================")
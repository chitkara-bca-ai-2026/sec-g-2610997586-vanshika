
sentence = input("Enter a sentence: ")

vowels = 0
consonants = 0
digits = 0
spaces = 0
special_chars = 0

vowel_set = "aeiouAEIOU"

for char in sentence:
    if char.isalpha():
        if char in vowel_set:
            vowels += 1
        else:
            consonants += 1
    elif char.isdigit():
        digits += 1
    elif char == " ":
        spaces += 1
    else:
        special_chars += 1

words = len(sentence.split())
total_chars = len(sentence)
total_letters = vowels + consonants

if total_letters > 0:
    vowel_percentage = (vowels / total_letters) * 100
else:
    vowel_percentage = 0.0

print("========================================")
print("DOCUMENT ANALYSIS REPORT")
print("========================================")
print(f"Sentence: {sentence}")
print(f"Total characters: {total_chars}")
print()
print("--- Character Breakdown ---")
print(f"{'Words:':<20}{words}")
print(f"{'Vowels:':<20}{vowels}")
print(f"{'Consonants:':<20}{consonants}")
print(f"{'Digits:':<20}{digits}")
print(f"{'Spaces:':<20}{spaces}")
print(f"{'Special characters:':<20}{special_chars}")
print()
print("--- Summary ---")
print(f"Total letters: {total_letters}")
print(f"Vowel percentage: {vowel_percentage:.1f}%")
print()
print("========================================")
print("Analysis Complete!")
print("========================================")
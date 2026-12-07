
print("===== STRING UTILITY TOOL =====")

text = input("Enter a word or sentence: ")

clean_text = text.lower().replace(" ", "")

reverse_text = clean_text[::-1]

if clean_text == reverse_text:
    print("Palindrome: Yes")
else:
    print("Palindrome: No")

words = text.split()

word_count = len(words)

print("Total Words:", word_count)

vowels = "aeiou"
vowel_count = 0

for ch in text.lower():
    if ch in vowels:
        vowel_count += 1

print("Total Vowels:", vowel_count)


print("==============================")
print("Thank you for using String Utility!")

print("===== TEXT ANALYZER =====")
text = input("Enter a word or sentence: ")
word = text.replace(" ", "").lower()
if word == word[::-1]:
    print("Palindrome: Yes")
else:
    print("Palindrome: No")
words = text.split()
print("Total words:", len(words))
vowels = "aeiou"
vowel_count = 0
consonant_count = 0
for char in text.lower():
    if char.isalpha():
        if char in vowels:
            vowel_count += 1
        else:
            consonant_count += 1
print("Total vowels:", vowel_count)
print("Total consonants:", consonant_count)
print("===== ANALYSIS COMPLETED =====")
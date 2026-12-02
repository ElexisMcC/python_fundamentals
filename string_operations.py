"""
Program: String Operations

Description:
This program demonstrates string transformation
and analysis by reversing text, changing its case,
counting words, and identifying palindromes.
"""

while True:
    text = input("Enter a sentence: ").strip()

    if 1 <= len(text) <= 500:
        break
    else:
        print("Enter between 1 and 500 characters.")
        # String transformation
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Reversed:", text[::-1])
# String analysis
words = text.lower().replace(";", "").replace(".", "").replace(",", "").split()

print("Word count:", len(words))
print("Character count:", len(text))

palindromes = [w for w in words if w == w[::-1]]
print("Palindromes:", palindromes)

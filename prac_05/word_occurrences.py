"""
CP1404
Word Occurrences
Estimate: 22 minutes
Actual:27 minutes
"""

text = input("Text: ").lower() #Makes the input case-insensitive
words = text.split() #split into a list of words
word_counts = {}


for word in words:
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

for word in sorted(word_counts): #this sorts the words in alphabetical order
    print(f"{word:10}: {word_counts[word]}")
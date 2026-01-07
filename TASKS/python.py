#Check whether a string contains a given word (ignore case)
text = "Python is a Programming Language"
word = "programming"

result = word.lower() in text.lower()
print(result)

#Count the number of words in a string
text = "Python is easy to learn"

words = text.strip().split()
print(len(words))

#Find the first and last occurrence of a character
text = "python"
ch = "o"

first = text.find(ch)
last = text.rfind(ch)

print("First occurrence:", first)
print("Last occurrence:", last)

#Remove all extra spaces (keep only single spaces)
text = "  Python    is   very    easy  "

result = " ".join(text.split())
print(result)

#Capitalize the first letter of each word
text = "python is very easy"

result = text.title()
print(result)

#Check whether a string ends with a specific character or word
text = "learning python"
word = "python"

print(text.endswith(word))

# Replace all vowels with * in a string
text = "programming"

vowels = "aeiouAEIOU"
result = ""

for ch in text:
    if ch in vowels:
        result += "*"
    else:
        result += ch

print(result)


#Check whether two strings are anagrams
str1 = "listen"
str2 = "silent"

str1 = str1.lower()
str2 = str2.lower()

print(sorted(str1) == sorted(str2))

# Extract username from an email ID
email = "user@gmail.com"

username = email.split("@")[0]
print(username)

#Count how many times a specific word appears in a sentence
sentence = "python is easy and python is powerful"
word = "python"

count = sentence.lower().split().count(word.lower())
print(count)

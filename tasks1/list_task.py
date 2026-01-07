#Squares of numbers ,Create a list of squares for numbers from 1 to 10.
numbers=[1,2,3,4,5,6]
square=[]
for n in numbers:
    square.append(n)
print(square)    

#Even numbers,Generate a list of even numbers between 1 and 20
numbers=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
even=[]
for n in range(1,21):
    if n%2==0:
        even.append(n)
print(even)        

#First letters, Given a list of words, extract the first letter of each word.
#Example: ["apple", "banana", "cherry"] → ["a", "b", "c"]
fruits=["apple", "banana", "cherry"]
first_letters = []

for word in fruits:
    first_letters.append(word[0])

print(first_letters)

#Convert to uppercase, Given a list of strings, convert all of them to uppercase
words = ["apple", "banana", "cherry"]
upper_words=[]
for w in words:
    upper_words.append(w.upper())
print(upper_words)    

#Numbers divisible by 3,Create a list of numbers between 1 and 30 that are divisible by 3.
numbers=[1,2,3,4,5,6,7,8,9,190,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]
divisible=[]
for n in range(1,31):
    if n %3==0:
        divisible.append(n)
print(divisible)        
        
#Length of words,Given a list of words, make a list of their lengths.
#Example: ["hi", "hello"] → [2, 5]
words=["hi", "hello"]
lengths = []
for w in words:
    lengths.append(len(w))
print(lengths)

#Odd squares,Generate a list of squares of odd numbers from 1 to 15.
odd_numbers=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
odd_squares=[]
for n in range(1,16):
    if n%2!=0:
        odd_squares.append(n**2)
print(odd_squares)

#Filter vowels, From a string "programming", create a list of vowels only.
text = "programming"
vowels = "aeiou"
result = []
for ch in text:
    for ch in vowels:
        result.append(ch)
print(result)        

# Negative numbers,Generate a list of negative numbers for numbers 1 to 10.
#Example: [ -1, -2, -3, ... -10 ]
numbers=[-1,-2,-3,-4,-5,-6,-7,-8,-9,-10]
negative_numbers=[]
for n in numbers:
    if n<0:
        negative_numbers.append(n)
print(negative_numbers)

# Multiples of 5,Create a list of multiples of 5 between 1 and 50.
multiple_of_five=[]
for n in range(1,51):
    if n%5==0:
        multiple_of_five.append(n)
print(multiple_of_five)        

#Square roots,Generate a list of square roots for numbers from 1 to 10.
numbers = [1,2,3,4,5,6,7,8,9,10]
square_root=[]
for n in numbers:
    squ= n** 0.5
    square_root.append(squ)
print(square_root)        

#Words with ‘a’,From a given list of words, create a new list containing only words that have the letter "a".
words = ["apple", "dog", "cat", "pen"] 
common_letter="a"
words_with_a=[]
for l in words:
    if common_letter in l:
        words_with_a.append(l)

print(words_with_a)
#Double the numbers, Given a list of numbers, make a new list where each number is doubled.
nums = [2, 5, 7]  #[4, 10, 14]
numbers=[]
for n in nums:
        numbers.append(n*2)
print(numbers)        

# Numbers ending with 5,Create a list of numbers between 1 and 100 that end with 5.
#Example: Output → [5, 15, 25, ..., 95]
numbers=[]
for n in range(1,101):
    if n%10==5:
        numbers.append(n)
print(numbers)        

#Remove spaces, From a string "I love Python", generate a list of characters without spaces.
#Example: → ['I','l','o','v','e','P','y','t','h','o','n']

word="i love python"
word_space=[]

for w in word: 
    if w!=" ":
        word_space.append(w)
print(word_space)    

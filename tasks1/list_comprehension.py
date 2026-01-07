#Create a list of squares for only even numbers from a given list.
#Sample Input: [1, 2, 3, 4, 5, 6]
#Sample Output: [4, 16, 36]
numbers=[1, 2, 3, 4, 5, 6]
even_numbers={num**2 for num in numbers if num%2==0}
print(even_numbers)
# Extract words longer than 5 characters from a sentence.
#Sample Input: "Python programming is very interesting"
#Sample Output: ['Python', 'programming', 'interesting']
text="Python programming is very interesting"
text_word={w for w in text.split() if len(w) > 5}
print(text_word)
# Convert a dictionary of student marks to grade using dict comprehension.
#Sample Input: {"Aju": 92, "Binu": 76, "Chandru": 64}
#Sample Output: {'Aju': 'A', 'Binu': 'B', 'Chandru': 'C'}
grade={"Aju": 92, "Binu": 76, "Chandru": 64}
result={k:"A"if v>=90 else "B" if v>=70 else "C" for k,v in grade.items()}
print(result)

#Extract unique vowels used in a word using set comprehension.
#Sample Input: "communication"
#Sample Output: {'o', 'u', 'a', 'i'}
text="communication"
vowels="aeiou"
vowels={t for t in text if t in vowels}
print(vowels)
#  Build a list of tuples (number, cube) for numbers divisible by 3 from 1–30.
#Sample Output: [(3, 27), (6, 216), ..., (30, 27000)]
numbers = range(1, 31)
num=[(n, n**3) for n in numbers if n % 3 == 0]
print(num)

#Reverse each word in a list using comprehension.
text= ['python', 'django', 'react']
#Sample Output: ['nohtyp', 'ognaid', 'tcaer']
result={n[::-1] for n in text  }
print(result)
#Generate a dictionary of number: factorial for numbers 1–10.
#Sample Output: {1:1, 2:2, 3:6, ..., 10:3628800}
number=range(1,11)
fact=1
result={fact for n in number if fact*n }
print(result)
# Flatten a nested list using comprehension.
#Sample Input: [[1,2], [3,4], [5,6]]
#Sample Output: [1,2,3,4,5,6]


#Get squares of odd numbers but store them as strings.
numbers= [1,2,3,4,5]
#Sample Output: ['1','9','25']
result=[str(n**2) for n in numbers if n%2!=0]
print(result)
# Create a dictionary of character frequencies using comprehension.
text= "banana"
#Sample Output: {'b':1, 'a':3, 'n':2}
result={ch:text.count(ch) for ch in text }
print(result)
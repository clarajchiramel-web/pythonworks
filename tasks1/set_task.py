#Create a Set Create a set of fruits: {"apple", "banana", "orange"}.
#Print the set. Try adding "apple" again. What happens?
fruits={"apple", "banana", "orange"}
print(fruits)
fruits.add("apple")
print(fruits)

#Start with a set {"red", "green"}.
"""Add "blue".
Remove "green".
#Try removing "yellow" safely without error
"""
colours= {"red", "green"}
colours.add("blue")
print(colours)
colours.remove("green")
print(colours)
colours.discard("yellow")
print(colours)

#Membership Test Check if "python" is in the set {"java", "c++", "python", "ruby"}.
program={"java", "c++", "python", "ruby"}
print("python" in program)


# Union and Intersection Suppose two friends have favorite sports:Find all unique sports they like.
#Find sports liked by both.
friend1 = {"cricket", "football", "hockey"}
friend2 = {"tennis", "football", "cricket"}
all_friends=friend1.union(friend2)
print(all_friends)

all_friends=friend1.intersection(friend2)
print(all_friends)
all_friends=friend1.difference(friend2)
print(all_friends)
all_friends=friend1.intersection(friend2)
print(all_friends)

mobile_trends = {"Samsung", "Apple", "OnePlus", "Vivo"}
budget_brands = {"Vivo", "Realme", "OnePlus"}
#Find brands that are not budget-friendly.
#difference
budget_friendly=mobile_trends.difference(budget_brands)
print(budget_friendly)

# Symmetric Difference,Find vehicles that are in only one of the sets
a = {"car", "bike", "bus"}
b = {"bike", "train", "flight"}
vehicles=a.symmetric_difference(b)
print(vehicles)

 #Unique Words from a Sentence Given the sentence:Find all unique words using a set
text = "Python is easy and Python is powerful"
unique_words = set(text.split())
print(unique_words)

#Duplicate Detection,Use a set to find duplicate elements.
numbers = [1, 2, 3, 2, 4, 5, 1, 6]
seen = set()
duplicates = set()

for num in numbers:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)

print("Duplicate elements:", duplicates)

#Students in Courses
python_students = {"Alice", "Bob", "Charlie"}
ml_students = {"Bob", "David", "Eve"}
#Find students who study both Python and ML.
students=python_students.intersection(ml_students)
print(students)
#Find students who study only Python.
students=python_students.difference(ml_students)
print(students)
#Find students enrolled in either Python or ML (or both).
students=python_students.union(ml_students)
print(students)

#Set Comprehension ,Create a set of squares of numbers from 1 to 10 but include only even numbers.
squares = {num**2 for num in range(1, 11) if num % 2 == 0}
print(squares)











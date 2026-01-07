3. #given a list fruits = ["apple", "banana", "cherry", "apple"],
#remove all duplicates and print the updated list

list_fruits = ["apple", "banana", "cherry", "apple"]

unique_fruits = []
for fruit in list_fruits:
    if fruit not in unique_fruits:
        unique_fruits.append(fruit)

print(unique_fruits)
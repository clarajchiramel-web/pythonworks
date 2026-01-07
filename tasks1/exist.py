#Write a Python program to check whether a given element exists in a set or not.

num={1,2,3,4,5,6}

element = int(input("Enter a number to check: "))

if element in num:
    print(element, "exists in the set.")
else:
    print(element, "does not exist in the set.")


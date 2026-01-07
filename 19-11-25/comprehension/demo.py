"""
comprehension is a easiest way for creating list/tuple/set/dict
result=[return iteration condition]==list comprehension
python dir(class)give all methods of that class
"""
#add_five
arr=[1,2,3,4,5]
add_five=[num+5 for num in arr]
print(add_five)

#odd_numbers
odd_numbers=[num for num in arr if num%2!=0]
print(odd_numbers)

#even_numbers
even_numbers=[num for num in arr if num%2==0]
print(even_numbers)

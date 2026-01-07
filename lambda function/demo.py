"""
annonymous function with single expression
no need of def anf function name
eg:def add(num1,num2):
       return n1+n2
in case of lambda:
add=lambda n1,n2:n+n2
print(add(2))
odd_even= lambda n:"odd" if n%2!=0 else "even"
prinnt(odd_even(1))

"""

#add
add=lambda n1,n2:n1+n2
print(add(2,6))
#odd_even
odd_even= lambda n:"odd" if n%2!=0 else "even"
print(odd_even(1))
#square
square= lambda n:n**2
print(square(2))
#is_negative
is_negative= lambda n:True if n<0 else False
print(is_negative(-2))
#century year
is_century_year= lambda year: True if year%100==0 else False 
print(is_century_year(2024))
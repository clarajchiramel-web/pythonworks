num1 =int(input("enter num1" ))

num2 =int(input("enter num2" ))
 
num1_last_digit=num1 % 10
num2_last_digit= num2 % 10

sum =num1_last_digit + num2_last_digit

print(sum > 6)

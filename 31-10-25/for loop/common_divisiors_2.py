#display common divisiors numbers of two numbers

num1=int(input("enter num1" ))
num2=int(input("enter num2" ))

small_number =min(num1,num2)

for i in range(1,small_number+1):
    if num1%i==0 and num2%i==0:
        print(i)
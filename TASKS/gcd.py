def gcd (num1,num2):

   gcd = 1
   small_number = min(num1, num2)
   for i in range(1, small_number + 1):
        if num1 % i == 0 and num2 % i == 0:
            gcd = i
   return gcd

num1 = int(input("Enter number1: "))
num2 = int(input("Enter number2: "))  
print(gcd(num1,num2))    
        
   

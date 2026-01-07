def is_perfect_number(number):
    flag=True
number=int(input("enter number "))   

sum=0

for i in range(1,number):
    if number%1==0:
        sum=sum+i

    print(sum==number)    
        
        


      

      
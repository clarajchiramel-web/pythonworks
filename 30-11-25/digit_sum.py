number =int(input("enter number"))#567

sum=0#18

while(number!=0):#567!=0 56!=0 5!=0

    digit=number%10#567%10=7 56%10=6 5%10=5

    sum=sum+digit

    number=number//10#567//10=56 56//10=5 5//10=0

print(sum)    
limit=int(input("enter limit "))
sum_odd=0
sum_even=0
for i in range (1,limit+1):
    if i%2==0:
        sum_even+=i
    else:
        sum_odd+=1

print("sum_even=",sum_even)
print("sum_odd=",sum_odd)        

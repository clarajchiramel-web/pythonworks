arr=[1,5,7,9,12,15,16,19,20]
for num in arr:
    if num % 2 == 0:
        print(num, "is even")


for num in arr:
    if num % 2 != 0:
        print(num, "is odd")        


count = 0
for num in arr:
    if num % 2 != 0:   
        count += 1

print("Total odd numbers:", count)
        

        
count = 0
for num in arr:
    if num % 2 == 0:  
        count += 1

print("Total even numbers:", count)
        


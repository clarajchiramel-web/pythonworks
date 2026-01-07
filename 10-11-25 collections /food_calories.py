food_calories=[1400,1300,1500,1600,1700,1800,1200]
food_calories[3]=1650
print(food_calories)
print(food_calories[5])

for c in food_calories:
    print(c)
print("=========")
for c in range(0,len(food_calories)):
    print(food_calories[c])

print("========")
#display all food calories where calories>1500

for c in food_calories:
    if c>1500:
        print(c)    
print("======")
#total calories

total=0
for c in food_calories:
    total+=c
print(total)        
print("=======")

#average 

average =total/len(food_calories)
print(average)

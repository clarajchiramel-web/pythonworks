#Using a set comprehension, create a set of all even numbers between 1 and 20 that are divisible by 3.

num={1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20}

for n in num:
    if n%2==0 and n%3==0:
        print(n)
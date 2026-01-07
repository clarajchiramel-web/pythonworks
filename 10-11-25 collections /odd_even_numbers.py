#w.a.p to create 2 new list from numbers odd_num and even_num

numbers=[1,34,45,43,24,26,27]
evens=[]
odds=[]

for n in numbers:
    if n%2==0:
        evens.append(n)

    else:
        odds.append(n) 
print(evens)
print(odds)           


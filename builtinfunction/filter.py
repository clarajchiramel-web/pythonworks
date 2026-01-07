lst=[10,11,12,13,14,15]
#evens
evens=list(filter(lambda n:n%2==0,lst))
print(evens)

#odds
odds=list(filter(lambda n:n%2!=0,lst))
print(odds)

#What’s the difference between remove() and discard() methods in a set?
#Write code that shows how they behave differently when the element does not exist.

s={1,2,3,4}

s.discard(10)   
print("After discard:", s)

s.remove(1)
print(" remove",s)
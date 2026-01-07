"""Set from String Operations
Given two strings:"""

s1 = "python"
s2 = "typhon"

#Use sets to check if they are anagrams of each other (i.e., contain the same unique characters).
set1 = set(s1)
set2 = set(s2)


are_anagrams = set1 == set2

print(are_anagrams)
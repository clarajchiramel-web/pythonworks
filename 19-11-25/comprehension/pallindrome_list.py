#palindrome
words=["radar","level","dam","madam","act","cat"]
palindrome=[w for w in words if w==w[::-1]]
print(palindrome)


#count of palindrome 
words=["radar","level","dam","madam","act","cat","radar","level","madam","malayalam"]
palindrome={w: words.count(w) for w in words if w == w[::-1]}
print(palindrome)
def is_palindrome(word):
    word=word.casefold()
    if word==word[::-1]:
        return True
    else:
        return False
    
print(is_palindrome("madam"))    

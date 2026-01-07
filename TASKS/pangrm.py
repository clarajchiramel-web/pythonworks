# word="the qucik brown fox jumps over lazy dog"


# creata function is_pangram with one parameter word
# function should return True if word is pangram return false otherwise

def is_pangram_text(word):
    ALPHABETS="abcdefghijklmnopqrstuvwxyz"
    is_pangram=True

    for al in ALPHABETS:
        if al not in word:
            is_pangram=False
            break

    return is_pangram

print(is_pangram_text("hello world"))    
print(is_pangram_text("the qucik brown fox jumps over lazy dog"))

    
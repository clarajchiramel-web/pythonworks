#display word1 is a container of word2

word1="racecar"
word2="car"

is_container=True
for ch in word2:
    if ch in word1:
        pass
    else:
        is_container=False
        break
print(is_container)    


set_word1=set(word1)
set_word2=set(word2)
is_container=set(word1).issuperset(set(word2))
print(is_container)

def is_container(word1,word2):
    set_word1=set(word1)
    set_word2=set(word2)

    return set_word1.issuperset(set_word2)
print(is_container("racecar","race"))
print(is_container("racecar","car"))
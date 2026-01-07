"""Task

words = ["hello","hai","hello","is"]

Q1 W.A.P Display list of recursive words.
Q2 W.A.P Display list of non-recursive words."""


#recursive
words = ["hello","hai","hello","is"]
recursive_word=[]

for i in words:
    occurance=words.count(i)
    if occurance>1 and i not in recursive_word:
        recursive_word.append(i)

print(recursive_word)        

#non recursive
words = ["hello","hai","hello","is"]
non_recursive=[]

for i in words:
    occurance=words.count(i)
    if occurance==1:
        non_recursive.append(i)
print(non_recursive)        

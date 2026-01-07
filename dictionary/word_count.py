words=["hai","hello","hai","hello","python"]
#word_count
#{hai=2,hello=2,python=1}
word_count={}
for w in words:
    if w in word_count:
        word_count[w]+=1
    else:
        word_count[w]=1
print(word_count)            

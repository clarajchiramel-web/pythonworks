#recursive character
word="ABBAACCAB"

wc={}
for w in word:
    if w in wc:
        print(w,"is the first recursive character")
        break
    else:
        wc[w]=1    

#w.a.p to display all recursive character
word="a man a plan a canal panama"
wc={}
for ch in word:
    if ch in wc:
        wc[ch]+=1
    else:
        wc[ch]=1

for k,v in wc.items():
    if v>1 and k.isalpha():
        print(k)                    


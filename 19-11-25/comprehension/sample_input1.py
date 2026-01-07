"""
input=[2,3,4,5]
output=[9,11,10,12]
"""
arr=[2,3,4,5]
total=sum(arr)
result={total-n for n in arr}
print(result)

#each word occurance

text="this is a python program for word count this program is simple"
words=text.split(" ")
print(words)

result={t:words.count(t) for t in words}
print(result)
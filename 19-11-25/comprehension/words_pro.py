#display a word starts with pro
words=["program","python","profession","project","prison","performance"]

pro_list=[w for w in words if w.startswith("pro")]

print(pro_list)

#w.a.p generate new list contain words ending with on
words=["program","python","profession","project","prison","performance"]

on_list=[n for n in words if n.endswith("on")]

print(on_list)

#display num in squares in dict form
arr=[1,2,3,4,5]

squares={num:num**2 for num in arr}

print(squares)

#dict form in occurance method
arr=[10,20,11,20,10,10,20,12,13]

result={num:arr.count(num) for num in arr}

print(result)

#string method
text="programming"

result={t:text.count(t) for t in text}

print(result)
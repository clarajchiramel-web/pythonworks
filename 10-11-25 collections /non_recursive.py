#w.a.p display list of non recursive numbers
arr=[10,11,12,13,13,13,8,10,9]
non_recursive=[]

for i in arr:
    occurance=arr.count(i)
    if occurance==1:
        non_recursive.append(i)
print(non_recursive)


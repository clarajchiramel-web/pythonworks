lst=["10","20","hello","300","hai","4 00"]
#sum , min ,max ,sort
numbers=[]
for el in lst:
    try:
        num=int(el)
        numbers.append(num)
    except Exception as e:
        continue
print(numbers) 

max_num=max(numbers)
min_num=min(numbers)
sort_num=sorted(numbers)
total_num=sum(numbers)

print(max_num)
print(min_num)
print(total_num)
print(sort_num)
        


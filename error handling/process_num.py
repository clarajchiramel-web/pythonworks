file_path="python-works/error handling/numbers.txt"
fr=open(file_path,"r",encoding="utf-8")
all_nums=[]
for line in fr:
    line=line.rstrip("\n")
    try:
        num=int(line)
        all_nums.append(num)
    except Exception as e:
        continue
even_nums=[]
for num in all_nums:
    if num%2==0:
        even_nums.append(num)
even_count={num:even_nums.count(num) for num in even_nums}    
print(even_count) 

max_value=max(even_count.values())
print(max_value)

freq=[k for k,v in even_count.items()if v==max_value]
print(freq)

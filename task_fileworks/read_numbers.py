file_path="/Users/nannu/Desktop/development-journery/python-works/task_fileworks/task1"



odd_numbers = []
even_numbers = []


fr=open(file_path, "r") 
for line in fr:
    num = int(line.strip())  
    if num % 2 == 0:
            even_numbers.append(num)
    else:
            odd_numbers.append(num)


print("Odd numbers:", odd_numbers)
print("Even numbers:", even_numbers)
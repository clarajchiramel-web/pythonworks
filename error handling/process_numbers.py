File_path = "python-works/error handling/numbers.txt"

try:
    fr = open(File_path, "r")
    lst = []

    for line in fr:
        line = line.rstrip("\n")
        try:
            num = int(line)
            lst.append(num)
        except:
            continue  

   
    print("Max :", max(lst))
    print("Min :", min(lst))
    print("Sum :", sum(lst))
    
    number_count = {num: lst.count(num) for num in lst}

   
    max_value = max(number_count.values())

    
    freq = [k for k, v in number_count.items() if v == max_value]

    print("Most frequent numbers:", freq)

except Exception as e:
    print("Error:", e)


    


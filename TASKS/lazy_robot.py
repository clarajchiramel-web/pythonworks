#robot supposed to count from 1 to 10 but skip number 7 bcz its sleepy

number=int(input("enter number"))




for number in range(1,11):
    if number==7:
        print("robot is sleepy")

    else:
        print("not sleepy")    
    
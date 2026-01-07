#display numbers from start to stop

start=int(input("enter start"))
stop=int(input("enter stop"))

if start < stop:
    for number in range (start,stop):
        print(number)

else:
    for number in range (start,stop,-1):
        print(number)        
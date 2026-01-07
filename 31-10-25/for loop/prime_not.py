#display number is prime or not

number=int(input("enter number"))

if number > 1:
    for i in range(2, number):   # start from 2, not 1
        if number % i == 0:      # if divisible by any number other than 1 and itself
            print(number, "is not a prime number")
            break
    else:
        print(number, "is a prime number")
else:
    print(number, "is not a prime number")

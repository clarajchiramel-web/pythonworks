i = 1
while (i<=20):
    if i % 3 == 0 and i % 5 == 0:
        print(i, "is FizzBuzz")
    elif i % 3 == 0:
        print(i, "is Fizz")
    elif i % 5 == 0:
        print(i, "is Buzz")
    else:
        print(i)
    i += 1

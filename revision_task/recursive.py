#Python Recursion Questions

#1️⃣ Write a recursive function to print numbers from 1 to N.
def print_numbers(n):
    if n == 0:
        return
    print_numbers(n - 1)
    print(n)

print_numbers(5)

#2️⃣ Write a recursive function to find the sum of first N natural numbers.
def sum_n(n):
    if n == 0:
        return 0
    return n + sum_n(n - 1)

print(sum_n(5))   # 15

#3️⃣ Write a recursive function to find the factorial of a number.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120


#4️⃣ Write a recursive function to find the Nth Fibonacci number.
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(6))  # 8


#5️⃣ Write a recursive function to count the number of digits in a given number.
def count_digits(n):
    if n == 0:
        return 0
    return 1 + count_digits(n // 10)

print(count_digits(12345))  # 5

#6️⃣ Write a recursive function to find the sum of digits of a number.
def sum_digits(n):
    if n == 0:
        return 0
    return (n % 10) + sum_digits(n // 10)

print(sum_digits(123))  # 6

#7️⃣ Write a recursive function to reverse a number.
def reverse_number(n, rev=0):
    if n == 0:
        return rev
    return reverse_number(n // 10, rev * 10 + n % 10)

print(reverse_number(1234))  # 4321

#8️⃣ Write a recursive function to check whether a string is a palindrome.
def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])

print(is_palindrome("madam"))  # True


#9️⃣ Write a recursive function to find the power of a number
#Example: power(2, 5) → 32
def power(a, b):
    if b == 0:
        return 1
    return a * power(a, b - 1)

print(power(2, 5))  # 32

#🔟 Write a recursive function to find the greatest common divisor (GCD) of two numbers.
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

print(gcd(24, 18))  # 6
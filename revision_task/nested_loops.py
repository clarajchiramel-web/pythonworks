#1. Print Table of Sums

#Using nested loops, print sums of pairs:

"""
1+1=2  1+2=3  1+3=4
2+1=3  2+2=4  2+3=5
3+1=2  3+2=4  3+3=6
"""
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}+{j}={i+j}", end="  ")
    print()

#2. Print:

"""
R R R R
R S S R
R S S R
R R R R
"""
for i in range(4):
    for j in range(4):
        if i == 0 or i == 3 or j == 0 or j == 3:
            print("R", end=" ")
        else:
            print("S", end=" ")
    print()


#3. X-Pattern with 1s

#For n = 5:

"""
1   0   0   0   1
0   1   0   1   0
0   0   1   0   0
0   1   0   1   0
1   0   0   0   1
"""
n = 5

for i in range(n):
    for j in range(n):
        if i == j or i + j == n - 1:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()

#4. Triangular 1s Pattern
"""
1 0 0 0
1 1 0 0
1 1 1 0
1 1 1 1
"""
n = 4

for i in range(n):
    for j in range(n):
        if j <= i:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()

#5. Hollow Box With 1s

#For n = 5:

"""1 1 1 1 1
1 0 0 0 1
1 0 0 0 1
1 0 0 0 1
1 1 1 1 1
"""
n = 5

for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()

#6. Cross Pattern
"""0 0 1 0 0
0 0 1 0 0
1 1 1 1 1
0 0 1 0 0
0 0 1 0 0
"""
n = 5
mid = n // 2

for i in range(n):
    for j in range(n):
        if i == mid or j == mid:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()

#7. Print:

"""1 A A A
1 1 A A
1 1 1 A
1 1 1 1
"""
n = 4

for i in range(n):
    for j in range(n):
        if j <= i:
            print(1, end=" ")
        else:
            print("A", end=" ")
    print()

#8. Print:

"""A B C D
A B C D
A B C D
A B C D
"""
n = 4
letters = ['A', 'B', 'C', 'D']

for i in range(n):
    for j in range(n):
        print(letters[j], end=" ")
    print()

#9. Print:

"""A A A A
B B B B
C C C C
D D D D
"""
n = 4
letters = ['A', 'B', 'C', 'D']

for i in range(n):
    for j in range(n):
        print(letters[i], end=" ")
    print()

#10. Print:

"""A B C D
B C D A
C D A B
D A B C"""
n = 4
letters = ['A', 'B', 'C', 'D']

for i in range(n):
    for j in range(n):
        print(letters[(i + j) % n], end=" ")
    print()
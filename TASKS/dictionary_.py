# W.A.P to display recursive prime nembers.
numbers=[2,4,5,10,13,14,13,11,7,9,7]
words={}
def is_prime(n, d=2):
    if n <= 1:
        return False
    if d * d > n:
        return True
    if n % d == 0:
        return False
    return is_prime(n, d + 1)
 
for ch in numbers:
    if is_prime (ch):
        if ch in words:
            words[ch] += 1
        else:
            words[ch] = 1

print(words)


#W.A.P to display recursive palindromes.
words = ["cat", "act", "madam", "hello", "madam"]
wc={}
for w in words:
    if w == w[::-1]:
        if w in wc:
            wc[w]+=1
        else:
            wc[w]=1

for k,v in wc.items():
    if v>1:
        print(k)    
       
#W.A.P to display recessive leap years.

year = [2005, 2004, 2008, 2010, 2024, 2028, 2024, 2005]
word = {}

for y in year:
     if (y %100==0 and y % 400 == 0) or (y % 100 != 0 and y % 4 == 0):  
        if y in word:
            word[y] += 1
        else:
            word[y] = 1


for k, v in word.items():
    if v > 1:
        print(k)


#W.A.P to display recursive armstrong numbers.
numbers=[150,151,153,148,153,1634,1700,1634,153]
def armstrong_sum(num, power):
 
    if num == 0:
        return 0
    
   
    return (num % 10) ** power + armstrong_sum(num // 10, power)

def is_armstrong(num):
    digits = len(str(num))             
    total = armstrong_sum(num, digits) 
    return num == total                


numbers = [150,151,153,148,153,1634,1700,1634,153]


print("Armstrong numbers:")
for n in numbers:
    if is_armstrong(n):
        print(n)
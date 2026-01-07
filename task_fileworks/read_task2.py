file_path="/Users/nannu/Desktop/development-journery/python-works/task_fileworks/task2"
perfect_numbers = []


def is_perfect(n):
    if n < 1:
        return False
    total = 0
    for i in range(1, n):
        if n % i == 0:
            total += i
    return total == n


with open(file_path, "r") as f:
    for line in f:
        num = int(line.strip())
        if is_perfect(num):
            perfect_numbers.append(num)
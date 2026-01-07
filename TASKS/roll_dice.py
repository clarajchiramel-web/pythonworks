#function roll dice that stimulate rolling dice (numbers 1 to 6)and print result
import random

def roll_dice():
    r = random.randint(1, 7)
    print("Dice shows:", r)

roll_dice()
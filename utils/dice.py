import random

def roll_d20():
    return  random.randint(1,20)

def roll_d6():
    return random.randint(1, 6)

def roll_damage(base=1, bonus=0):
    return random.randint(1, base) + bonus


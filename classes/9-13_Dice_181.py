from random import randint

class Die:
    def __init__(self, sides=6):
        self.sides = sides
    
    def roll_die(self):
        return randint(1, self.sides)

test_throw = Die()
print(test_throw.roll_die())

test10 = Die(10)
print(test10.roll_die())

test20 = Die(20)
print(test20.roll_die())
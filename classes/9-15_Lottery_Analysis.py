from random import randint
from random import choice
import string

lottery = []
while len(lottery) < 10:
    lottery.append(randint(1, 9))

for letter in range(5):
    if letter not in lottery:
        lottery.append(choice(string.ascii_lowercase))

print(lottery)
print("Any ticket matching these 4 numbers or letters wins a prize: ")

my_ticket = []
for random in range(4):
    my_ticket.append(choice(lottery))
print(my_ticket)

test = []
attempts = 0
while test != my_ticket:
    test = []
    attempts += 1
    for random in range(4):
        test.append(choice(lottery))

print(test)
print(attempts)

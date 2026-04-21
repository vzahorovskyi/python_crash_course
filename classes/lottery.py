from random import randint
from random import choice

pool = list(range(10)) + ['a', 'b', 'c', 'd']

win = []
while len(win) < 4:
    win.append(choice(pool))

print(win)
ticket = []

attempts = 0
while win != ticket:
    ticket = []
    attempts += 1 
    for digit in range(4):
        ticket.append(choice(pool))

print(attempts)
print(ticket, win)
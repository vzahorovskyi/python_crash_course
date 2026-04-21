from random import randint
from random import choice
import string 

pool = list(string.ascii_lowercase[:5])

win = []
while len(win) < 3:
    win.append(choice(pool))

print(win)
ticket = []

attempts = 0
while win != ticket:
    ticket = []
    attempts += 1 
    for digit in range(3):
        ticket.append(choice(pool))

print(attempts)
print(ticket, win)

test = [chr(i) for i in range(ord('a'), ord('e') + 1)]
print(test)
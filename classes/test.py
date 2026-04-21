from random import randint
from random import choice

target = randint(1, 10)
attempts = 0

while True:
    guess = randint(1, 10)
    attempts += 1
    print(guess)
    
    if guess == target:
        print(guess, target)
        break


print(f"\n{target}")
print(guess)
print(f"Number of attempts: {attempts}")
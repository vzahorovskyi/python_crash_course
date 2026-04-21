from random import randint
from random import choice

chars = ['a', 'b', 'c', 1, 2, 3]
secret_pass = []
my_pass = []
attempts = 0
    
while len(secret_pass) < 3:
    secret_pass.append(choice(chars))

while secret_pass != my_pass:
    my_pass = []
    for char in range(3):
        my_pass.append(choice(chars))
    attempts += 1
    
print(my_pass, secret_pass)
print(f"Attempts: {attempts}")
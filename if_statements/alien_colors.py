alien_color = "red"
if alien_color == "green":
    print("You just earned 5 point!")
else: 
    print("You just earned 10 points!")

print('\nNext test')

if alien_color == "green":
    print("You just earned 5 points!")
if alien_color != "green":
    print("You just earned 10 points!")

print('\nNext test')

alien_color = "green"
if alien_color != "red":
    print("You just earned 5 point!")

print("\nNext task")

alien_color = "green"
if alien_color == "green":
    print("You just earned 5 point!")
elif alien_color == "yellow": 
    print("You just earned 10 points!")
elif alien_color == "red":
    print("You just earned 15 points!")

print('\nNext test')
alien_color = "yellow"
if alien_color == "green":
    print("You just earned 5 point!")
elif alien_color == "yellow": 
    print("You just earned 10 points!")
elif alien_color == "red":
    print("You just earned 15 points!")

print('\nNext test')
alien_color = "red"
if alien_color == "green":
    print("You just earned 5 point!")
elif alien_color == "yellow": 
    print("You just earned 10 points!")
elif alien_color == "red":
    print("You just earned 15 points!")

age = 18
if age < 2:
    print("You're a baby!")
elif age >= 2 and age < 4:
    print("You're a toddler.")
elif age >= 4 and age < 13:
    print("you're".capitalize(), "a kid.")
elif age >= 13 and age < 20:
    print("You're a teenager.")
elif age >= 20 and age < 65:
    print("You're an adult.")
else:
    print("You're an elder.")

favourite_fruits = ['strawberries', 'bananas', 'mangos']
if "mangos" in favourite_fruits:
    print(f"You really like {favourite_fruits[2].upper()}!")
if "strawberries" in favourite_fruits:
    print(f"Your really like {favourite_fruits[0].strip()}!")
if 'cherries' in favourite_fruits:
    print("You really like cherries!")
else:
    print("You don't like cherries!")
favourite_fruits.sort(key=len, reverse=True)
print(*favourite_fruits, sep=", ")
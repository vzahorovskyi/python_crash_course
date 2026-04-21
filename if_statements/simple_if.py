answer = 17
if answer != 42:
    print("This is not the correct answer. Please try again!")

sports_car = "Ferrari"
print(sports_car.lower() == "ferrari")

jeans = "Favourite"
if jeans.lower() == "favourite":
    print("This is my favourite jeans!")

blue_color = "Blue"
print(blue_color.upper() == "BLUE")

red = "red"
print(red == "Red")

number_18 = 19
if number_18 > 10:
    print(True)

if number_18 == 17 or number_18 == 19: 
    print(True)

if number_18 > 10 and number_18 < 20:
    print("This is true")

list = ['john', 'david', 'sofie']
name = "David"
if name.lower() in list:
    print("David is on the list.")
else:
    print("David is not on the list")

age = 12
if age < 4:
    price = 0
elif age < 18:
    price = 25 
else:
    price = 40
print(f"Your admission cost is ${price}")
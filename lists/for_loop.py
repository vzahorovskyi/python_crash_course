pizzas = ['margherita', 'pepperoni', 'mortadella']
for pizza in pizzas:
    print(f"I really like {pizza.title()} pizza.")
print("I really love pizza!")

animals = ['wolf', 'tiger', 'lion']
for animal in animals:
    print(f"{animal.title()} is not a domestic animal.")
print("Those are wild animals.")

for value in range(6):
    print(value)
numbers = list(range(1, 6))
print(*numbers, sep=", ")

squares = []
for value in range(1, 11):
    squares.append(value ** 2)
print(squares)

friend_pizzas = pizzas[:]
print(*(pizza.title() for pizza in friend_pizzas), sep=", ")
pizzas.insert(1, 'veggie')
friend_pizzas.append('diablo')
print(pizzas)
print(friend_pizzas)

print("My favourite pizzas are: " + ", ".join(
pizza.title() for pizza in pizzas)
)
print("My friends favourite pizzas are: " + ", ".join(
pizza.title() for pizza in friend_pizzas
)
)
for pizza in friend_pizzas:
    print(pizza.title())
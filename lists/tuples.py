foods = ('apples', 'chicken broth', 'rice and veggies', 'juice', 'chocolate '
'bars'
)
print(foods)
for food in foods:
    print(food.title())

foods = ('oranges', 'chicken broth', 'fish and chips', 'juice', 'chocolate '
'bars'
)
print("Here is a new menu, enjoy!")
for food in foods:
    print(food.title())

print("Here is a new menu, enjoy: " + ", ".join(food.title() for food in foods))
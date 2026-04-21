my_foods = ['pizza', 'falafel', 'carrot cake']
friends_food = my_foods[:]
friends_food.append('ice cream')
print(friends_food)
print(my_foods)
friends_food.insert(-1, "cannoli")
print(friends_food)
print(f"The first three items in the list are: \n{my_foods[:3]}.")
print(f"My favourite items from the list are: \n{my_foods[:-1]}.")
print(f"My favourite items from the end of the list are \n{my_foods[-3:]}.")
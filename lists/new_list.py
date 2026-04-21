cars = ['honda', 'toyota', 'bmw', 'mercedes']
cars.sort(reverse=True)
print(*cars, sep=', ')

new_cars = ['honda', 'toyota', 'bmw', 'mercedes']
print(cars)
print("\nHere is a sorted list")
print(sorted(cars))
print("\nHere is original")
print(cars)
cars.reverse()
print(cars)
print(len(cars))
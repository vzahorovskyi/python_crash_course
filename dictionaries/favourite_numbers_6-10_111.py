favourit_numbers = {
    "John": [5, 6],
    "Frank": [11, 15, 7],
    "Alice": [12],
    "Kevin": [13, 27],
    "Paul": [1, 100],
    }
for name, numbers in favourit_numbers.items():
    if len(numbers) >= 2:
        print(f"{name.title().strip()}'s favourite numbers are:")
    else: 
        print(f"{name.title().strip()}'s favourite number is:")
    for number in numbers:
        print(f"{number}")
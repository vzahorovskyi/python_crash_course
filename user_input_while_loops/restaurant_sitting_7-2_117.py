seats = input("How many people are in your dinning group? ")
seats = int(seats)

if seats > 8:
    print("Sorry, you'll have to wait for a table.")
else:
    print("Your table is ready.")
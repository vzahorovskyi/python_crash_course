favourite_places = {"John": ['Sydney', 'Melburn'],
                    "Kate": ['New York', 'London'],
                    "Mathew": ['Kyiv'],
                    }
print(favourite_places)
for name, places in favourite_places.items():
    print(f"{name}'s favorite places are:")
    for place in places:
        print(f'\t{place.title()}')
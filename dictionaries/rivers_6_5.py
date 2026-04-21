rivers = {'nile': 'egypt',
          'dnipro': 'ukraine',
          'rhine': 'germany',
          }

for river, country in rivers.items():
    print(f"The {river.title()} river runs through {country.title()}.")
print("test")

for river in rivers.keys():
    print(f"{river.title()}")
print()

for country in rivers.values():
    print(f"{country.title()}")
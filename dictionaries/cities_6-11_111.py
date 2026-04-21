cities = {
    'new york': {
        'country': "The United States of America",
        'population': "10 million",
        'fact': "Empire State Building is located there",        
        },
    'barcelona': {
        'country': "Spain",
        'population': "2 million",
        'fact': "Sagrada Familia is one of the tallest cathedrals in the world",
        },
    'kyiv': {
        'country': "Ukraine",
        'population': "3 million",
        'fact': "Saint Sofia is located there",
        },        
    }

for city, info in cities.items():
    print(f"{city.title()} info:")
    for key, value in info.items():
        print(f"\t{key}:{value}")
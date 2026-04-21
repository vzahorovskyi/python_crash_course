def city_coutry():
    city = input('Enter a city: ')
    country = input('Enter a country: ')
    cit_count = f"{city}, {country}"
    return cit_count.title()

print(city_coutry())
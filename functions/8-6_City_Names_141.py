def city_country(city, country):
    city_country_formatted = f"{city}, {country}"
    return city_country_formatted.title()

city_count = city_country("santiago", "chile")
print(city_count)
test = city_country("paris", "france")
print(test)
print(city_country("Kyiv", "Ukraine"))

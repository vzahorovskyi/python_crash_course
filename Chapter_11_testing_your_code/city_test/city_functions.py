def city_country(city, country, population=''):
    if population:
        cit_count = f"{city}, {country}".title() + " - population "
        cit_count += f"{population}"
    else:
        cit_count = f"{city}, {country}".title()
    return cit_count

print(city_country("santiago", "chile"))
print(city_country("sAntIaGo", "cHIle", 5000000))
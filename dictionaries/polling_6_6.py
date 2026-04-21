favourite_languages = {
    'jen': 'pyhton',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
    }

for value in favourite_languages.values():
    print(value.title())

people_list = ['john', 'SARAH', 'Phil', 'Ethan', 'mathew', 'jake']
for people in people_list:
    if people.lower().strip() in favourite_languages.keys():
        print(f"Thank you for responding, {people.title()}!")
    else:
        print(f"Please, take the poll, {people.title()}.")
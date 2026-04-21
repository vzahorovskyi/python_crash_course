John = {
    'first_name': 'John',
    'last_name': 'Smith',
    'age': 29,
    'city': 'Sydney' 
    }
Edward = {
    'first_name': 'Edward',
    'last_name': 'Sullivan',
    'age': 24,
    'city': 'Copenhagen'
    }
Julia = {
    'first_name': 'Julia',
    'last_name': 'Johnson',
    'age': 21,
    'city': 'Berlin'
    }

people = [John, Edward, Julia]

for person in people:
    print(f'first name:{person["first_name"]}\nlast name:{person["last_name"]}'
          f'\nage:{person["age"]}\ncity:{person["city"]}\n'
          )
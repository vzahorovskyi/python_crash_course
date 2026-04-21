Trixie = {'breed': 'german shepherd',
          'owner': 'Mathew',}
Bonnie = {'breed': 'french buldog',
          'owner': 'Marie',}
dogs = [Trixie, Bonnie]

for dog in dogs:
    print(f'Breed: {dog['breed'].title()}, Owner: {dog['owner'].title()}')
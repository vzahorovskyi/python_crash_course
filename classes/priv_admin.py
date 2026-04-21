from user import Users

class Admin(Users):
    def __init__(self, first_name, last_name, age, access_level=3):
        super().__init__(first_name, last_name, age, access_level)
        self.privileges = ['can add post', 'can ban user']
        self.privileges_atr = Privileges()
    def show_privileges(self):
        print(f"List of administrator's set of privileges:"
              f"\n{'\n'.join(self.privileges)}"
              )
        
class Privileges:
    def __init__(self):
        self.privileges = ['can add post', 'can ban user']
    
    def show_privileges_alt(self):
        print("List of administrator's set of privileges: ")
        for privilege in self.privileges:
            print(f'- {privilege}')

test = Admin('John', 'Travolta', 38, 1)
test.show_privileges()

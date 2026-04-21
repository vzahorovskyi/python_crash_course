class Users:
    """Simple class for user profile info"""
    def __init__(self, first_name, last_name, age, access_level=3):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age 
        self.access_level = access_level
        self.login_attempts = 0
    def describe_user(self):
        print(f"User {self.first_name.title()} {self.last_name.title()} " 
        f"is {self.age} years old and have acess level {self.access_level}.")
    def greet_user(self):
        print(f"Welcome back {self.first_name.title()} "
              f"{self.last_name.title()}.")
    def increment_login_attempts(self):
        self.login_attempts += 1
    def reset_login_attempts(self):
        self.login_attempts = 0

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

admin_prof = Admin('John', 'Travolta', 38, 1)
admin_prof.privileges_atr.show_privileges_alt()
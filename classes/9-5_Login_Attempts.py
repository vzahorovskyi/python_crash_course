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
    
user = Users("john", "smith", 18, access_level=1)
user.increment_login_attempts()
user.increment_login_attempts()
user.increment_login_attempts()
user.increment_login_attempts()
print(f"{user.login_attempts}")
user.reset_login_attempts()
print(f"{user.login_attempts}")






    

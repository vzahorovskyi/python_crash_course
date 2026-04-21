class Users:
    """Simple class for user profile info"""
    def __init__(self, first_name, last_name, age, access_level=3):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age 
        self.access_level = access_level
    def describe_user(self):
        print(f"User {self.first_name.title()} {self.last_name.title()} " 
        f"is {self.age} years old and have acess level {self.access_level}.")
    def greet_user(self):
        print(f"Welcome back {self.first_name.title()} "
              f"{self.last_name.title()}.")

admin = Users("volodymyr", "zahorovskyi", 28, "1")
guest = Users("timothee", "smith", 18)

admin.describe_user()
admin.greet_user()
guest.describe_user()
guest.greet_user()
class Restaurant:
    """A simple restaurant class"""
    def __init__(self, restauant_name, quisine_type):
        self.restaurant_name = restauant_name
        self.quisine_type = quisine_type
    
    def describe_restaurant(self):
        print(f"This is {self.quisine_type} food restaurant called "
              f"{self.restaurant_name}")
    def open_restauant(self):
        print(f"The restaurant {self.restaurant_name} is open.")
    
restaurant = Restaurant("Pamela", "italian")
print(f"{restaurant.restaurant_name}")
print(f"{restaurant.quisine_type}")

restaurant.describe_restaurant()
restaurant.open_restauant()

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
    
it_rest = Restaurant("Napule", "italian")
jp_rest = Restaurant("Kyoto", "japanese")
ff_rest = Restaurant("GreatWall", "chinese")

it_rest.describe_restaurant()
jp_rest.describe_restaurant()
ff_rest.describe_restaurant()

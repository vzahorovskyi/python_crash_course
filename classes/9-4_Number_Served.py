class Restaurant:
    """A simple restaurant class"""
    def __init__(self, restauant_name, quisine_type):
        self.restaurant_name = restauant_name
        self.quisine_type = quisine_type
        self.number_served = 0
    
    def describe_restaurant(self):
        print(f"This is {self.quisine_type} food restaurant called "
              f"{self.restaurant_name}")
    def open_restauant(self):
        print(f"The restaurant {self.restaurant_name} is open.")
    def set_number_served(self, customers):
        self.number_served = customers
    def increment_number_served(self, increment):
        self.number_served += increment
    
restaurant = Restaurant("Pamela", "italian")
print(f"The {restaurant.restaurant_name} restaurant has served "
      f"{restaurant.number_served} customers.")
restaurant.number_served = 10
print(f"The {restaurant.restaurant_name} restaurant has served "
      f"{restaurant.number_served} customers.")
restaurant.set_number_served(25)
print(f"The {restaurant.restaurant_name} restaurant has served "
      f"{restaurant.number_served} customers.")
restaurant.increment_number_served(17)
print(f"The {restaurant.restaurant_name} restaurant has served "
      f"{restaurant.number_served} customers.")




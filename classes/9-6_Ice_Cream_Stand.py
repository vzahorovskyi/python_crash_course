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

class IceCreamStand(Restaurant):
    """A child ice cream stand class inherits from Restaurant class"""
    def __init__(self, restaurant_name, quisine_type):
        super().__init__(restaurant_name, quisine_type)
        self.flavors = []
    def display_flavors(self):
        print("Enter flavors you want to add"
              "\npress q to quit")
        while True:
            add_flavors = input("Add flavour: ").strip().lower()
            if add_flavors == 'q':
                break
            self.flavors.append(add_flavors)
        print("Flavors:", self.flavors)

icecreamflavor = IceCreamStand("IceCreamMountain", "icecream")
icecreamflavor.display_flavors()
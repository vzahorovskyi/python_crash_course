def sandwich(*args):
    """This function prints sendwich ingredient"""
    print("Sandwich ingredients:")
    for arg in args:
        print(f"- {arg.title()}")
    
sandwich("salami")
sandwich("pastrami", "burrata", "exta cheese")
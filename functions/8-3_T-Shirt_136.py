def new_tshirt(size, text):
    """New T-Shirt order with size and text"""
    print(f"An {size.strip().upper()} sized t-shirt with '{text.strip()}' " 
          "printed on it."
          )

new_tshirt("xl", "test")
new_tshirt(size = "l ", text = "F1")
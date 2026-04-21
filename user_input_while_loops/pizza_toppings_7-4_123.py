prompt = "\nWould you like to add toppings to you pizza?"
prompt += "\nEnter 'quit' to stop adding toppings: "
prompt1 = "\nMore toppings:"

toppings = []
while True:
    if not toppings:
        message = input(prompt)
    else:
        message = input(prompt1)

    if len(toppings) >=3:
        print("\nToo much toppings")
        break
    
    if message.lower().strip() == 'quit':
        break
    if message.lower().strip() == 'q':
        break

    toppings.append(message)
    print(f"Adding {message} to your pizza.")

print("We will add:")
for topping in toppings:
    print(topping)
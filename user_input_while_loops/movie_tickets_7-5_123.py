prompt = "\nHow old are you?: "

while True:
    current_age = input(prompt)
    current_age = current_age.lower().strip()

    if current_age == 'quit' or current_age == 'q':
        print("Exiting the program.")
        break

    if not current_age.isdigit():
        print("Please enter your age.")
        continue

    current_age = int(current_age)

    if current_age < 3:
        print("Your ticket is free.")
    elif current_age <= 12:
        print(f"Your ticket is 10$.")
    else:
        print(f"Your ticket is 15$.")
    break
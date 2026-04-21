prompt1 = 'Please provide first number: '
prompt2 = 'Please provide second number: '
while True:
    try:
        number1 = int(input(prompt1))
        number2 = int(input(prompt2))
    except ValueError:
        print("Please enter numerical value.")
        continue
    else:
        print('Sum of your numbers:')
        print(number1 + number2)
        continue

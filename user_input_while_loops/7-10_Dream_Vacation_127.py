dream_vaction = {}

true_flag = True
while true_flag:
    user = input("What is your name? ")
    value = input("If you could visit one place in the world, where would "
                  "you go? "
                  )
    dream_vaction[user] = value
    
    while True:
        cont_poll = input("Would you like to let other person to take the "
                    "poll? (yes/no) "
                     ).lower().strip()
        if cont_poll == "no":
            true_flag = False
            break
        elif cont_poll == "yes":
            break 
        else:
            print("Please enter yes or no.")

for user, value in dream_vaction.items():
    print(f"{user.title()}'s dream vacation is {value.title()}")

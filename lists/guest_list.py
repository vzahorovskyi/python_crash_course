guest_list = ['Michael Jordan', 'Morgan Freeman', 'Paul Dano']
print(f"{guest_list[0]}, {guest_list[1]}, {guest_list[2]}")
print(*guest_list, sep=", ")
print(f"Dear {guest_list[0]}, would you like to have a dinner with me?")
#One of the guests can't make the dinner 
print(f"Unfortunately, Mr. {guest_list[1]} won't be able to join us for "
"dinner"
)
guest_list[1] = 'Angelina Jolie'
print(*guest_list, sep=', ')
print(f"Dear {guest_list[1]}, I'm excited to see you at the dinner party "
"tonight!"      
)
print(*guest_list)
print(f"Dear {', '.join(guest_list)}, I just found a bigger dining table so there will \
be three more people!")
guest_list.insert(1, 'Eric')
print(", ".join(guest_list))
guest_list.append("John")
print(", ".join(guest_list))
guest_list.insert(0, 'Victoria')
print(", ".join(guest_list))
print(f"Dear {", ".join(guest_list)}, I just found out that my new dinner "
"table will arrive late, so I have only two seats."
)
john_pop = guest_list.pop(-1)
print(f"Sorry, {john_pop}, I can't invite you to dinner.")
eric_pop = guest_list.pop(2)
print(f"Sorry, {eric_pop}, I can't invite you to dinner.")
victoria_pop = guest_list.pop(0)
print(f"Sorry, {victoria_pop}, I can't invite you to dinner.")
print(", ".join(guest_list))
print(f"Dear {', '.join(guest_list)}, you are still invited!")
del guest_list[0:3]
print(guest_list)
print(f"Dear all, the final number of people invited is {len(guest_list)}")
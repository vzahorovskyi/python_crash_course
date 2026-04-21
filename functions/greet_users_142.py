def greet_users(names):
    """Simple function for greeting users."""
    for name in names:
        message = f"Hello, {name.title()}."
        print(message)

users_list= ['ivor', 'jasmine', 'teodor']
users_list.append("john")
print(users_list)

greet_users(users_list)
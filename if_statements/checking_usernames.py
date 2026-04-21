current_users = ['aDmin ', 'top', 'user', 'operator', 'john']
current_lower = [user.lower().strip() for user in current_users]
new_users = ['best', 'Admin', 'melanie', 'ellis', 'frank']
for user in new_users:
    if user.lower().strip() in current_lower:
        print(f"The username {user} has already been taken. You need to enter a"
              " new username"
              )
    else:
        print(f"The username {user} is available")
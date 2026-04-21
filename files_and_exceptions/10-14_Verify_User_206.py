from pathlib import Path
import json

path = Path('username.json')

def get_stored_username(path):
    """Get stored username if available."""
    if path.exists():
        contents = path.read_text()
        username = json.loads(contents)
        return username
    else:
        return None

def get_new_username(path):
    """Prompt for a new username."""
    username = input("What is your name? ")
    contents = json.dumps(username)
    path.write_text(contents)
    return username

def greet_user():
    """Greet the user by name."""
    path = Path('username.json')
    username = get_stored_username(path)
    user_input = input(f"Is this the correct username: {username}?"
                       "\nyes or no answer: ")
    if user_input == 'yes' and username:
        print(f"Welcome back, {username}!")
    else:
        username = get_new_username(path)
        print(f"We'll remember you when you come back, {username}!")

def get_user_dict(path):
    """Prompt for user info"""
    user_info = {}
    user_info['username'] = input('Please enter username: ')
    user_info['login'] = input('Please enter login: ')
    user_info['privilage'] = input('Please enter privilage: ')
    contents = json.dumps(user_info)
    path.write_text(contents)
    contents1 = path.read_text()
    print(json.loads(contents1))

greet_user()
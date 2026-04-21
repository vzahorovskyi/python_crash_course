def build_profile(
        first, last, **user_info):
    """Build a dictionary containing everything we know about a user."""
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_profile = build_profile('volodymyr', 'zahorovskyi', age = 28, location =
    'Kyiv', occupation = 'engineer'
                             )
print(user_profile)
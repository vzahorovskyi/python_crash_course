first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
mssg = f"Hello, \n\n\t{full_name.title()}!" 
print(mssg)

favourite_language = "            python"
favourite_language = favourite_language.strip()

print(f" \n\t\t{favourite_language}")

test_url = "https://test.com"
no_prefix = test_url.removeprefix("https://")
print(no_prefix)
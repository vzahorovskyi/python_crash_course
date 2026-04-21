from pathlib import Path

path_cats = Path('files_and_exceptions/cats.txt')
path_dogs = Path('files_and_exceptions/dogs.txt')

try:
    cats = path_cats.read_text()
    dogs = path_dogs.read_text()
except FileNotFoundError as err:
    print(f"File {err.filename} not found.")
else:
    print(cats + '\n\n' + dogs)
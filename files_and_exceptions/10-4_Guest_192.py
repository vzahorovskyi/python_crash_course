from pathlib import Path

prompt = input('What is your name: ')

path = Path('files_and_exceptions/guest.txt')
path.write_text(prompt)

print(path.read_text())
from pathlib import Path

print("Please, enter the username or q to quit.")
string = ''
path = Path('files_and_exceptions/guest_book.txt')
while True:
    prompt = input('What is your username: ')
    if prompt.lower().strip() != 'q':
        string += prompt.strip().capitalize() + '\n'
        continue
    else:
        break
    
path.write_text(string)
print(path.read_text())
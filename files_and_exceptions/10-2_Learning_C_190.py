from pathlib import Path

path = Path(__file__).parent / 'learning_python.txt'
print(path)

contents = path.read_text()
print(contents)

string = ''

for line in contents.splitlines():
    string += line.replace('Python', 'C') + '\n'

print(string)

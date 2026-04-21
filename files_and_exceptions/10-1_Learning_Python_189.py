from pathlib import Path

path = Path(__file__).parent / 'learning_python.txt'
contents = path.read_text()
print(contents)

linestr = ''
for line in contents.splitlines():
    linestr += line + '\n'

print(linestr)


linestr = '\n'.join(contents.splitlines())

print(linestr)
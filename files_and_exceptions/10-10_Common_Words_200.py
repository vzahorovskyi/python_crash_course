from pathlib import Path

line = "Row, row, row your boat"
print(line.count('row'))
print(line.lower().count('row'))

path = Path('files_and_exceptions/Metamorphosis.txt')
test = path.read_text(encoding='utf-8')

print(test.count('the'))
print(test.count('the '))



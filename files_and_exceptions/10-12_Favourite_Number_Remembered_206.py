from pathlib import Path
import json

path = Path('files_and_exceptions/numbers.json')

def write_num(path):
    while True:
        try:
            f_num = int(input("What is you're favourite number: "))
            break
        except ValueError:
            print("Please eneter numerical value.")
            continue
    content = json.dumps(f_num)
    path.write_text(content)

def read_num(path):
    content1 = path.read_text()
    fav_num = json.loads(content1)
    print(f'I know your fav num: {fav_num}')

#write_num(path)
#read_num(path)

def num_exist(path):
    if path.exists():
        contents = path.read_text()
        num = json.loads(contents)
        print(f"Your fav num is {num}")
    else:
        inpt = input('What is your fav num?')
        contents = json.dumps(inpt)
        path.write_text(contents)
        print(f'I know your fav num: {inpt}')

num_exist(path)
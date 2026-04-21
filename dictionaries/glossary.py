glossary = {
    'string': 'a sequence of characters',
    'list': 'an ordered, changeable collection of items',
    'boolean': 'a True of False value',
    'tuples': 'an ordered, unchangeable collections of items',
    'for loops': 'a loop used to work through a sequence',
    '.keys() method': 'a method which shows only keys from a dictionary'
    '(default)',
    '.values() method': 'a method which shows only values from a dictionary',
    'print': 'a function that outputs text or values on a screen',
    'dictionary': 'unordered collection of key:value pairs',
    'if,elif,else': 'conditional statements used to test conditions and execute'
    ' code based on True of False results'
    }
for key, value in glossary.items():
    print(f"{key.title()}: {value}")
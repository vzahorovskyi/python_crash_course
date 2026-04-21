from collections import Counter
import plotly.express as px

languages = ["Python", "C", "Python", "Java", "C", "Python"]

{"Python": 3, "C": 2, "Java": 1}

my_dict = {}
for language in languages:
    if language in my_dict:
        my_dict[language] += 1
    else:
        my_dict[language] = 1

print(my_dict)

my_dict2 = Counter(languages)
my_dict_d = dict(my_dict2)

print(my_dict_d)

fig = px.bar(x=list(my_dict_d.keys()), y=list(my_dict_d.values()))
fig.show()

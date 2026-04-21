from operator import itemgetter
import requests
import json
import plotly.express as px

# Make an API call and check the response.
url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
r = requests.get(url)
print(f"Status code: {r.status_code}")

# Process information about each submission.
submission_ids = r.json()

submission_dicts = []
for submission_id in submission_ids[:30]:
    # Make a new API call for each submission.
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    print(f"id: {submission_id}\tstatus: {r.status_code}")
    response_dict = r.json()

    try:
        comments = response_dict['descendants']
    except KeyError:
        comments = 0
    
    # Build a dictionary for each article.
    submission_dict = {
        'title': response_dict['title'],
        'hn_link': f"https://news.ycombinator.com/item?id={submission_id}",
        'comments': comments,
    }
    submission_dicts.append(submission_dict)

dicts = json.dumps(submission_dicts, indent=4)
print(type(submission_dicts))
x, y, repo_links = [], [], []
for _ in submission_dicts:
    title = _['title']
    comments = _['comments']
    link = _['hn_link']
    repo_link = f"<a href='{link}'>{title}</a>"
    repo_links.append(repo_link)
    x.append(title)
    y.append(comments)


x_y_dict = dict(sorted(zip(x, y), key=itemgetter(1), reverse=True))
print(x_y_dict)
title = "Most Active Discussions on Hacker News"
labels = {'x': 'Title', 'y': 'num_of_comments'}
fig = px.bar(x=list(repo_links), y=list(x_y_dict.values()), title=title, 
             labels=labels, hover_name=repo_links)

fig.show()

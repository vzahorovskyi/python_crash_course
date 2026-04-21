import requests
import json
import plotly.express as px
from collections import Counter

# Make an API call and check the response.
url = "https://api.github.com/search/repositories"
url += "?q=language:python+"
url += "sort:stars+stars:>10000"

headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
print(f"Status code: {r.status_code}")

# Convert the response object to a dictionary.
response_dict = r.json()

test_pr = json.dumps(response_dict['items'][:1], indent=4)
print(test_pr)

# Process results.
print(f"Total repositories: {response_dict['total_count']}")
print(f"Complete results: {not response_dict['incomplete_results']}")

# Explore information about the repositories.
repo_dicts = response_dict['items']
print(f"Repositories returned: {len(repo_dicts)}")

print("\nSelected information about each repository:")
names, languages = [], []
for repo_dict in repo_dicts[:50]:
    print(f"Name: {repo_dict['name']}")
    print(f"Owner: {repo_dict['owner']['login']}")
    print(f"Stars: {repo_dict['stargazers_count']}")
    print(f"Repository: {repo_dict['html_url']}")
    print(f"Created: {repo_dict['created_at']}")
    print(f"Updated: {repo_dict['updated_at']}")
    print(f"Description: {repo_dict['description']}\n")
    names.append(repo_dict['name'])
    languages.append(repo_dict['language'])
lang_count = Counter(languages)
print(lang_count)
print(names)
print(languages)

fig = px.bar(x=list(lang_count.keys()), y=list(lang_count.values()))
fig.show()
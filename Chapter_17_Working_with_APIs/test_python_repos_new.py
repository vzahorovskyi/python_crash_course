import pytest
from python_repos_new import api_call_python 

print(api_call_python)
def test_api_call_python():
    """Is the status code of API call 200?"""
    r = api_call_python()
    assert r.status_code == 200
    
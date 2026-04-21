import pytest
from employee import Employee

@pytest.fixture
def test_empl():
    test_empl = Employee('John', 'Travolta', 100000)
    return test_empl

def test_give_default_raise(test_empl):
    test_empl.give_raise()
    assert test_empl.annual_salary == 105000

def test_give_custom_raise(test_empl):
    test_empl.give_raise(salary_raise=15000)
    assert test_empl.annual_salary == 115000
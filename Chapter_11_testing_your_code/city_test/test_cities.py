from city_functions import city_country

def test_city_country_func():
    """Does 'santiago, chile' work"""
    test_func = city_country('santiago', 'chile')
    assert test_func == 'Santiago, Chile'

def test_city_country_popul_func():
    """Does 'santiago, chile, 5000000' work"""
    test_func = city_country('santiago', 'chile', population=5000000)
    assert test_func == 'Santiago, Chile - population 5000000'
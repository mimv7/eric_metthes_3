from chapter_11 import name_function

def test_name_first_last():
    full_name = name_function('r','m')
    assert full_name == 'R M'

def test_name_first_last_middle():
    full_name = name_function('r','m','v')
    assert  full_name == 'R M V'

from  chapter_11 import city_country
def test_city_country():
    func_city_country = city_country('spb','russia')
    assert  func_city_country == 'Spb Russia'
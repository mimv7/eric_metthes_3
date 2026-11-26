from chapter_11 import name_function

def test_name_first_last():
    full_name_R_M = name_function('r','m')
    assert full_name_R_M == 'R M'

def test_name_first_last_middle():
    full_name_R_M_V = name_function('r','m','v')
    assert  full_name_R_M_V == 'R M V'
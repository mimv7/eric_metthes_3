from chapter_11 import name_function

def test_name_function():
    full_name_RM = name_function('r','m')
    assert full_name_RM == 'R M'
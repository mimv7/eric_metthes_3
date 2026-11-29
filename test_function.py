import pytest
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

from  chapter_11 import  AnonymousSurvey


@pytest.fixture()
def survey_language():
    question = 'what language you learn ?'
    survey_language = AnonymousSurvey(question)
    return survey_language

def test_store_single_response(survey_language):
    survey_language.store_response('Python')
    assert  'Python' in survey_language.responses

def test_store_three_response(survey_language):
    responses = ['Python','Javascript','C']
    for response in responses:
        survey_language.store_response(response)
    for response in responses:
        assert response in survey_language.responses

from  chapter_11 import Employee
@pytest.fixture()
def employee():
    employee = Employee('R', 'M', 200)
    return employee

def test_give_default_raise(employee):
    employee.give_raise()
    d_employeer = employee.salary
    assert  d_employeer == 5200

def test_give_custom_raise(employee):
    employee.give_raise(0)
    zero_emloyee = employee.salary
    assert zero_emloyee == 200

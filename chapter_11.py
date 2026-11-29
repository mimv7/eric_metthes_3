def name_function(first,last,middle=''):
    if middle:
        full_name = f'{first} {last} {middle}'
    else:
        full_name = f'{first} {last}'
    return full_name.title()

def city_country(city,country,population=''):
    if population:
        get_city_country = f'{city} {country} {population}'
    else:
        get_city_country = f'{city} {country}'
    return  get_city_country.title()

class AnonymousSurvey:
    def __init__(self,question):
        self.question = question
        self.responses = []

    def show_question(self):
        print(self.question)

    def store_response(self,new_response):
        self.responses.append(new_response)

    def show_results(self):
        print('servey results:')
        for response in self.responses:
            print(f'- {response}')

# question = 'what language you learn ?'
# survey_language = AnonymousSurvey(question)
# survey_language.show_question()
# while True:
#     response = input()
#     if response == 'q':
#         break
#     survey_language.store_response(response)
# survey_language.show_results()

class Employee:
    def __init__(self,name,surname,salary):
        self.name = name
        self.surname = surname
        self.salary = salary

    def give_raise(self,bonus=5000):
        self.salary += bonus

im = Employee('r','m',200)
im.give_raise()
print(im.salary)


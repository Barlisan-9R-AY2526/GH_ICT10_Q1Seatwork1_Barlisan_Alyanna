# Data Types in Python
from pyscript import display, document

# Declare variables
first_name = 'Alyanna'
middle_name = 'Libatique'
last_name = 'Barlisan'
_age = 15
height = 170.18
is_new_student = False
countries_to_visit = ['Korea', 'Japan', 'Italy']
favorite_fruits = {'mango', 'grape', 'grapefruit', 'tangerine', 'apple'}
days_of_week = ('Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')
best_friend = 'Sophia Picardo'

# Display variables
display(type(first_name), target='result')
display(type(_age), target='result')
display(type(height), target='result')
display(type(is_new_student), target='result')
display(type(countries_to_visit), target='result')
display(type(favorite_fruits), target='result')
display(type(days_of_week), target='result')
display(type(best_friend), target='result')

#Final Message
document.getElementById('result').innerHTML = f'Hello! My name is <i>{first_name} {middle_name} {last_name}</i>. I am {_age} years old. My height is {height} cm. I am a new student? {"Yes" if is_new_student else "No"}. I want to visit countries like {countries_to_visit[0]}, {countries_to_visit[1]}, {countries_to_visit[2]}. My favorite fruits are {list(favorite_fruits)[0]}, {list(favorite_fruits)[1]}, {list(favorite_fruits)[2]}, {list(favorite_fruits)[3]}, {list(favorite_fruits)[4]}. The days of the week are {days_of_week[0]}, {days_of_week[1]}, {days_of_week[2]}, {days_of_week[3]}, {days_of_week[4]}, {days_of_week[5]}, {days_of_week[6]}. My best friend is {best_friend}.'
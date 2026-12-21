dog = dict()
dog['name'] = 'oak'
dog['color'] = 'brown'
dog['breed'] = 'cool'
dog['legs'] = '4'
dog['age'] = '5'

student = {'first_name': 'name', 'last_name': 'l_name', 'gender': 'male', 'marital_status': 'unmarried', 'skills': ['c','python'], 'country': 'india', 'city': 'gurgaon', 'address': 'adr'}
print(len(student))
print(student['skills'], type(student['skills']))
student['skills'].append('autocad')
print(student.keys())
print(student.values())
print(student.items())
del student['address']
del student
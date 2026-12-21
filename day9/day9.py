person={
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
    }
if 'skills' in person:
    print(person['skills'][len(person['skills']) // 2])
if 'skills' in person and 'Python' in person['skills']:
    print(True)
else: print(False)
if len(person['skills']) == 2 and 'Javascript' and 'React' in person['skills']:
    print('He is a front end developer')
elif len(person['skills']) == 3 and 'Node' and 'Python' and 'MongoDB' in person['skills']:
    print('He is a backend developer')
elif 'Node' and 'React' and 'MongoDB' in person['skills']:
    print('He is a fullstack developer')
else: print('unknown title')
if person['is_married']:
    print(f'{person["first_name"]} {person["last_name"]} lives in {person['country']}. He is married.')
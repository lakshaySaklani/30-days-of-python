string = 'Thirty' + 'Days' + 'Of' 'Python'

string2 = 'Coding' + 'For' + 'All'

company = 'Coding For All'

print(company)

print(len(company))

company = company.upper()

company = company.lower()

'Coding For All'.capitalize()
'Coding For All'.title()
'Coding For All'.swapcase()

'Coding For All'[7:]

'Coding For All'.find('Coding')

'Coding for all'.replace('Coding', 'Python')

'Python for Everyone'.replace('Everyone', 'All')

'Coding for All'.split(' ')

"Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon".split(',')

'Coding for All'[0]

'Coding for All'[-1]

'Coding for All'[10]

string3 = 'Python for Everyone'
string4 = ''
for i in string3:
    if i.isupper():
        string4 += i

string5 = 'Coding for All'
string6 = ''
for i in string5:
    if i.isupper():
        string6 += i

'Coding for All'.index('C')
'Coding for All'.index('F')
'Coding for All'.index('I')

'You cannot end a sentence with because because because is a conjunction'.index('because')
'You cannot end a sentence with because because because is a conjunction'.rindex('because')
'You cannot end a sentence with because because because is a conjunction'[31:54]

'You cannot end a sentence with because because because is a conjunction'.find('because')

'Coding for All'.startswith('Coding')
'Coding for All'.endswith('coding')

' Coding for All '.strip()

'30DaysOfPython'.isidentifier()
'thirty_days_of_python'.isidentifier()

' '.join(['Django','Flask','Bottle','Pyramid','Falcon'])

print(f'I am enjoying this challenge.\nI just wonder what is next.')

print(f'Name\tAge\tCountry\tCity\nAsabeneh\t250\tFinland\Helsinki')

radius = 10
area = 3.14 * radius ** 2
print(f'The area of a circle with radius {radius} is {area} meters square.')

print(f'8 + 6 = {8 + 6}\n8 - 6 = {8 - 6}\n8 * 6 = {8 * 6}\n8 / 6 = {8 / 6}\n8 % 6 = {8 % 6}\n8 // 6 = {8 // 6}\n8 ** 6 = {8 ** 6}')
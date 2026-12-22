numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
num_filter = [number for number in numbers if number <= 0]

list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat_list = [item for sublist in list_of_lists for item in sublist]

list_of_tuples = [(number, *(number ** power for power in range(6))) for number in range(11)]

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
flat_countries = [[country.upper(), country.upper()[:3], city.upper()] for sublist in countries for country, city in sublist]

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
list_of_dicts = [{'country': country.upper(), 'city': city.upper()} for sublist in countries for country, city in sublist]

names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
names_list = [f'{first_name} {last_name}' for sublist in names for first_name, last_name in sublist]

# Write a lambda function which can solve a slope or y-intercept of linear functions.
lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)
lambda x1, y1, x2, y2: y1 - ((y2 - y1) / (x2 - x1)) * x1
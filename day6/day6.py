joe = ('joe',)
adina = ('adina',)
siblings = joe + adina
lst = list(siblings)
lst.append('mama')
lst.append('dada')
family_members = tuple(lst)
print(family_members)
siblings,parents = family_members[:2],family_members[2:]
fruits = tuple()
vegetables = tuple()
animal_products = tuple()
food_stuff_tp = fruits + vegetables + animal_products
food_stuff_lt = list(food_stuff_tp)
food_stuff_lt[len(food_stuff_lt) // 2]
food_stuff_lt[:3]
food_stuff_lt[-4:-1]
del food_stuff_tp
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
'Estonia' in nordic_countries
'Iceland' in nordic_countries
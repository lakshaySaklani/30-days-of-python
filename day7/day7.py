# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

print(len(age))
print(len(set(age)))

# a string holds any data thats enclosed inside two single or double quotes ('' / ""), its immutable
# a list holds data that can be indexed by its numerical position, its ordered. stored inside square brackets ([]), its mutable
# a tuple holds data just like a list, except its immutable and ordered. stored inside parantheses (())
# a set works just like a mathematical set, it holds one element only once no matter how many times its entered into the set. its unordered and mutable. stored inside curly braces ({})

string1 = set('I am a teacher and I love to inspire and teach people.'.split(' '))
print(len(string1))

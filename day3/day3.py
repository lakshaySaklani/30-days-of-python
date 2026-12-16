my_age = 20
my_height = 172.5
complex = 6 + 5j

base = input('Enter base: ')
height = input('Enter height: ')

print(f'The area of the triangle is {int(base) * int(height)}')

side_a = input("Enter side a: ")
side_b = input("Enter side b: ")
side_c = input("Enter side c: ")

print(f'The perimeter of the triangle is {int(side_a) + int(side_b) + int(side_c)}')

length = input("Enter the length of the rectangle: ")
width = input("Enter the width of the rectangle: ")

print(f"The area of the rectangle is {int(length) * int(width)} and the perimeter is {2 * (int(width) + int(length))}")

radius = input("Enter the radius of the circle: ")

print(f'The area of the circle is {3.14 * (int(radius) ** 2)} and the circumfernce is {2 * 3.14 * int(radius)}')

# in the equation y = 2x - 2, the slope is the coefficient of x i.e., 2
print(f'The y intercept of the equation y = 2x - 2 is {(2 * 0) - 2} and the x intercept of the equation is {(0 + 2) / 2}')

point_1 = (2,2)
point_2 = (6,10)

print(f'The slope between the two points is {(point_2[1] - point_1[1]) / (point_2[0] - point_1[0])}')

print(f'The length of python is {len('python')} and the length of dragon is {len('dragon')}')
print('python' == 'dragon')

print('on' in ('python' and 'dragon'))

print('jargon' in 'I hope this course is not full of jargon')

print('on' not in ('python' and 'dragon'))

print(f'The length of the string python is {len('python')}, the value as a float is {float(len('python'))} and that converted to a string is {str(float(len('python')))}')

number = input("Enter a number: ")
print('The number is even') if int(number) % 2 == 0 else print('The number is odd')

print((7 // 3) == int(2.7))

print(type('10') == type(10))

print(int(9.8) == 10)

hours = input('Enter hours: ')
rate_per_hour = input('Enter rate per hour: ')

print(f'Your weekly earning is {int(hours) * int(rate_per_hour)}')

years_lived = input("Enter number of years you have lived: ")

print(f'You have lived for {int(years_lived) * 365 * 24 * 60} seconds.')

for i in range(1,6):
    print(f'{i} {int(i / i)} {i} {i ** 2} {i ** 3}')
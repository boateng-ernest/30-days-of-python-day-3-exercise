#30 Days of python-day 3 exercise

#Q1
age = 7

#Q2
height = 6.1

#Q3
complex_number = 1 + 1j

#Q4
base = float (input('Enter base: '))
height = float(input('Enter height: '))
area=0.5 * base * height
print ("the area of the triangle is: ", area)

#Q5
side_a = float(input('Enter side a: '))
side_b = float(input('Enter side b: '))
side_c = float(input('Enter side c: '))
perimeter = side_a + side_b + side_c
print ('The perimeter of the triangle is: ', perimeter)

#Q6
length = float(input('Enter length: '))
width = float(input('Enter width: '))
area = length * width
perimeter = (2 * (length + width))
print ('The area of a rectangle is : ' , area)
print ('The perimeter of a rectangle is: ' , perimeter)

#Q7
import math
r = float(input('entr r: '))
area = (math.pi * r * r)
circumference = c = (2 * math.pi * r)
print('The area of a circle is: ', area)
print('The circumference of a circle is: ', circumference)

#Q8
m = 2
b = -2

print("Slope:", m)
print("Y-intercept:", b)

x_intercept = 1   # when y = 0
print("X-intercept:", x_intercept)

#Q9
import math

x1, y1 = 2, 2
x2, y2 = 6, 10

slope = (y2 - y1) / (x2 - x1)
distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

#Q10
print("Slope between points:", slope)
print("Distance between points:", distance)

#Q11
x = int(input("Enter x value: "))
y = x**2 + 6*x + 9
print("Value of y:", y)

print("When x = -3, y =", (-3)**2 + 6*(-3) + 9)

#Q12
print(len("python"))
print(len("dragon"))
print(len("python") == len("dragon"))

#Q13
print('on' in 'python' and 'on' in 'dragon')

#Q14
sentence = 'I hope this course is not full of jargon'
print ('jargon' in sentence)

#Q15
print(not ('on' in 'dragon' and 'on' in 'python'))

#Q16
length =len('python')
length_float =float(length)
length_str = str(length)

print(length_float)
print(length_str)

#Q17
number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")

#Q18
print(7 // 3 == int(2.7))

#Q19
print(type('10') == type(10))

#Q20
print(int(float('9.8')) == 10)

#Q21
hours = float(input('enter hours: '))
rate = float(input('enter rate per hour: '))
weekly_earning = hours * rate
print('Your weekly earning is ' , weekly_earning)

#Q22
years = int(input("Enter number of years you have lived: "))

seconds = years * 365 * 24 * 60 * 60

print("You have lived for", seconds, "seconds.")

#Q23
for i in range(1, 6):print(i, 1, i, i**2, i**3)

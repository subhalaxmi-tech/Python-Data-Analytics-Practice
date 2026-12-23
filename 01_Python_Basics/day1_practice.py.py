# Level 1 – Basic coding
# Q1. Personal information

# Create three variables:
# - name – your name
# - age – your age
# - city – your city
# Print all three values.
name='Subha'
age=24
city='Bangalore'
print(name,age,city)

# Q2. Basic calculations
# Create two variables:
# a = 25
# b = 10
# Print their:
# - Addition
# - Subtraction
# - Multiplication
# - Division

a=25
b=10
c=a+b
d=a-b
e=a*b
f=a/b
print(c,d,e,f)

# Q3. Data types

# Create these variables:
# name = "Subha"
# age = 24
# height = 4.11
# is_student = True

# Print the data type of each variable using type().
name = "Subha"
age = 24
height = 4.11
is_student = True
print(type(name),type(age),type(height),type(is_student))

# Q4. Variable updating

# Write a program that:
# 1. Stores salary = 25000.
# 2. Increases salary by 5000.
# 3. Prints the updated salary.
salary=25000
updated_salary=salary+5000
print(updated_salary)

# Level 2 – Type checking and conversion
# Q5. Type conversion

# Create:
# num = "100"

# Convert it into an integer and add 50. Print the result.
num='100'
result=int(num)+50
print(result)

# Q6. Convert data types

# Create:
# price = 99

# Convert it into:
# - Float
# - String
# Print the converted values and their data types.
price = 99

float_price = float(price)
string_price = str(price)

print(float_price)
print(type(float_price))

print(string_price)
print(type(string_price))

# Q7. Type checking

# Create these variables:
# a = 100
# b = 25.5
# c = "Python"
# d = True

# Use isinstance() to check whether:
# - a is an integer.
# - b is a float.
# - c is a string.
# - d is a boolean.
a = 100
b = 25.5
c = "Python"
d = True
print(isinstance(a,int))
print(isinstance(b,float))
print(isinstance(c,str))
print(isinstance(d,bool))
# print((isinstance(a,int)),(b,float),(c,str),(d,bool))

# Level 3 – Practical thinking
# Q8. Student marks calculator

# Create variables for three subjects:
# maths = 85
# science = 90
# english = 80

# Calculate:
# - Total marks
# - Average marks
# Print both.
maths = 85
science = 90
english = 80

Total_marks=maths+science+english
Average_marks=Total_marks / 3
print('Total:',Total_marks)
print('Average:',Average_marks)

# Q9. User input

# Write a program that asks the user to enter:
# - Name
# - Age
# Print a message:

# My name is Subha and I am 24 years old.

# Use input().
name=input('Enter your name: ')
age=int(input('Enter your age: '))
print('My name is', name,'and I am', age,'years old.')

# Q10. Mini challenge – Bill calculator

# A customer purchases:
# - 2 notebooks costing ₹50 each.
# - 3 pens costing ₹10 each.
# Calculate and print:
# - Notebook total
# - Pen total
# - Grand total
notebook_price = 50
pen_price = 10

a = int(input("Total number of notebooks: "))
b = int(input("Total number of pens: "))

total_notebooks = a * notebook_price
total_pens = b * pen_price

grand_total = total_notebooks + total_pens

print("Notebook total:", total_notebooks)
print("Pen total:", total_pens)
print("Grand total:", grand_total)

# 1. Increase basic_salary = 30000 by 15%.
salary = 30000
increase = salary * 0.15
updated_salary = salary + increase
print(updated_salary)

# 2. Convert "250" into an integer and multiply it by 2.
num="250"
print(int(num)*2)

# 3. Calculate the average of 75, 85 and 95.
number=75,85,95
avg=sum(number)/3
print(avg)




























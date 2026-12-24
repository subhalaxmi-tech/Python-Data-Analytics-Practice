# Section 1: Variables and Data Types
# Q1. Employee Details

# Create variables for:
# - Employee name
# - Employee ID
# - Salary
# - Department
# Print all details using an f-string.
emp_name='Subha'
emp_id='1'
salary='80000'
department='Data engineer'
print(f"Employee Name: {emp_name}, Employee ID: {emp_id}, Employee Salary: {salary}, Employee Department: {department}")

# Q2. Salary Calculation

# An employee earns ₹35,000 per month.
# 1. Calculate their annual salary.
# 2. Calculate a 10% annual bonus.
# 3. Display the total annual income.
emp_salary_per_month=35000
emp_annual_salary=emp_salary_per_month*12
annual_bonus=(emp_annual_salary*10)/100
total_annual_income=annual_bonus+emp_annual_salary
print(F"Employee salary per month: {emp_salary_per_month:.0f}") #:.2f or :.0f inside an f-string to control decimal places
print(F"Employee annual salary: {emp_annual_salary:.0f}")
print(F"Employee annual bonus: {annual_bonus:.2f}")
print(F"Employee total annual income: {total_annual_income:.2f}")

# Section 2: Strings and Lists
# Q3. String Operations

# Given:
# text = "python for data analytics"

# Perform the following:
# 1. Convert the string to uppercase.
# 2. Count the number of characters.
# 3. Replace "python" with "SQL".
# 4. Check whether "data" exists in the string.
text = "python for data analytics"
print(text.upper())
print(len(text))
print(text.replace("python","SQL"))
print("data" in text)

# Q4. List Operations

# Given:
# numbers = [12, 45, 23, 67, 34, 89, 10]

# Find:
# 1. The largest number.
# 2. The smallest number.
# 3. The sum of all numbers.
# 4. The average.
# 5. A new list containing only numbers greater than 30.
numbers = [12, 45, 23, 67, 34, 89, 10]
print(max(numbers))
print(min(numbers))
print(sum(numbers))
avg=sum(numbers)/len(numbers)
print(avg)
new_list=[]
for num in numbers:
    if num>30:
        new_list.append(num)
print(new_list)

# Section 3: Conditions and Loops
# Q5. Student Result

# Given:
# marks = 78

# Write a program to display:
# - 90 and above: Grade A
# - 75–89: Grade B
# - 60–74: Grade C
# - Below 60: Fail
marks = 78 
if marks>90:
    print("Grade A")
elif marks>=75 and marks<89:
    print("Grade B")
elif marks>=60 and marks<74:
    print("Grade C")
else:
    print("Fail")

# Q6. Even Numbers

# Given:
# numbers = [10, 15, 22, 33, 40, 51, 60, 75]

# Use a loop to:
# 1. Print all even numbers.
# 2. Count the even numbers.
# 3. Calculate their total.
# Section 4: Dictionaries
numbers = [10, 15, 22, 33, 40, 51, 60, 75]
even_count=0
even_sum=0
for num in numbers:
    if num%2==0:
        print("Even number:",num)
        even_count+=1
        even_sum+=num
print("Total even numbers:", even_count)
print("Sum of even numbers:", even_sum)

# Q7. Student Marks Analysis

# Create this dictionary:
# students = {
#     "Asha": 85,
#     "Rahul": 65,
#     "Priya": 92,
#     "Amit": 72,
#     "Neha": 88
# }

# Write a program to:
# 1. Print all student names.
# 2. Calculate the average marks.
# 3. Find the student with the highest marks.
# 4. Display students who scored above 75.
students = {
    "Asha": 85,
    "Rahul": 65,
    "Priya": 92,
    "Amit": 72,
    "Neha": 88
}
print(students.keys())
print(sum(students.values()))
print(sum(students.values())/len(students))
max_marks=max(students.values())
for name,marks in students.items():
    if marks==max_marks:
        print(name, marks)
for name, marks in students.items():
    if marks>75:
        print(name, marks)







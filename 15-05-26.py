import datetime

# Make Calculator

a = int(input("Entre value of A: "))
b = int(input("Entre value of B: "))

print("Addition:", a + b)
print("Substraction:", a - b)
print("multiplication:", a * b)
print("Division:", a / b)

# Find remainder

a = int(input("Entre value of A: "))
b = int(input("Entre value of B: "))

print("Remainder:", a % b)

# Calculate area of rectangle and circle

length = int(input("Entre lenght of rectangle: "))
width  = int(input("Entre width of rectangle: "))

radius = int(input("Entre radius of circle: "))

area_of_rect = length * width
area_of_circle = 3.14 * (radius ** 2)

print("Area of Rectangle:", area_of_rect)
print("Area of Circle: ", area_of_circle)


# Calculate simple intrest

principal_amount = int(input("Entre principal amount: "))
intrest_rate = int(input("Entre annual intrest rate: "))
duration_time = int(input("Entre time duration in years:"))

simple_intrest = (principal_amount * intrest_rate * duration_time) / 100

print("Your intrest is:", simple_intrest)


# Check greater numbers between two inputs

a = int(input("Entre value of A: "))
b = int(input("Entre value of B: "))

if(a>b):
    print("Greater number is:", a)
else:
    print("Greater number is:", b)


# Check number is equal or not

a = 10
b = int(input("Entre value of B: "))

if(a == b):
    print("Numbers are equal")
else:
    print("Numbers are not equal")


# Check voting eligibility

age = int(input("Entre your age: "))

if(age >= 18):
    print("You are eligible for votting")
else:
    print("You are not eligible for votting")


# Find largest among 3 numbers

a = int(input("Entre value of A: "))
b = int(input("Entre value of B: "))
c = int(input("Entre value of C: "))

if(a > b and a > c):
    print("Largest number is:", a)
elif(b > a and b > c):
    print("Largest number is:", b)
else:
    print("Largest number is:", c)

# Check pass/fail based on marks

marks = int(input("Entre your marks: "))

if(marks > 33):
    print("You are PASS")
else:
    print("You are FAIL")


# Check if number is between 1 to 100

number = int(input("Entre any number: "))

if(number >= 1 and number <= 100):
    print("Number is between 1 to 100")
else:
    print("number is not between 1 to 100")


# Login system

un = "Raj Jivani"
pw = "Qwerty"

username = input("Entre your username: ")
password = input("Entre your Password: ")

if(un == username and pw == password):
    print("Login Successfully")
else:
    print("Login Failed")


# Check if number is divisible by 3 and 5

number = int(input("Entre any number: "))

if((number % 3) == 0 and (number % 5) == 0):
    print("Number is divisible by 3 and 5")
else:
    print("Number is not divisible by 3 and 5")


# Validate Input

age = int(input("Entre your age: "))
city = input("Entre your city name: ")

if(age >= 18 and city == "Surat"):
    print("You can vote")
else:
    print("You can not vote")


# Increment and Decrement number

a = 100

a += 1
print(a)

a -= 1
print(a)



# Use +=, -=, *= in calculations

a = 100

a += 10
print(a)

a -= 20
print(a)

a *= 2
print(a)


# Create running total(add number step by step)

i = 0

while i <= 100:
    print(i)
    i += 1


# Salary increment Calculator

salary = int(input("Entre your salary: "))
increment  = int(input("Entre increment in percentage: "))

salary += (salary * increment) / 100

print("New Salary:", salary)

# Discount calculation using assignment operators

total_price = int(input("Entre total price: "))
discount_rate = int(input("Entre discount in percentage: "))

discount = (total_price * discount_rate) / 100

total_price -= discount

print("Price after discount:", total_price)

# Student Marks => calculate total & average

marks = []
mark1 = int(input("Mark 1: "))
mark2 = int(input("Mark 2: "))
mark3 = int(input("Mark 3: "))

marks.append(mark1)
marks.append(mark2)
marks.append(mark3)

mark_length = len(marks)

total_marks = 0
i = 0

while i < mark_length:
    total_marks += marks[i]
    i += 1

print("Total marks of Student:", total_marks)
print("Average marks:", total_marks / mark_length)


# Bill Generator

price = int(input("Entre Price: "))
tax_rate = int(input("Entre tax rate in percentage: "))

tax = (price * tax_rate) / 100

price += tax

print("Bill is:", price)


# Age Calculator 

birth_year = int(input("Entre your birth year: "))

current_year = datetime.datetime.now().year

age = current_year - birth_year

print("Your age is:", age)

# Even/Odd and Positive/Negative check

number = int(input("Entre any number: "))

if(number % 2 == 0):
    if(number > 0):
        print("Number is Positive and Even")
    else:
        print("Number is Negative and Even")
else:
    if(number > 0):
        print("Number is Positive and Odd")
    else:
        print("Number is Negative and Odd")
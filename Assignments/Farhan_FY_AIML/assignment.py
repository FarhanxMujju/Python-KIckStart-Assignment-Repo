# Q1
print("Name: Farhan Shabbir Shaikh")
print("Class: FY AI & ML")
print("College: Zeal College of Engineering and Research, Pune")

# Q2
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)
if b != 0:
    print("Quotient:", a / b)
else:
    print("Cannot divide by zero")

# Q3
r = float(input("Enter radius: "))
print("Area:", math.pi * r * r)
print("Circumference:", 2 * math.pi * r)

# Q4
p = float(input("Enter principal: "))
r = float(input("Enter rate: "))
t = float(input("Enter time in years: "))
print("Simple interest:", p * r * t / 100)

# Q5
a = input("Enter a: ")
b = input("Enter b: ")
a, b = b, a
print("After swapping: a =", a, "b =", b)

# Q6
n = int(input("Enter a number: "))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")

# Q7
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
print("Largest:", max(a, b, c))

# Q8
y = int(input("Enter a year: "))
if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")

# Q9
marks = float(input("Enter marks out of 100: "))
if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")

# Q10
n = int(input("Enter a number for table: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)

# Q11
n = int(input("Enter a number for factorial: "))
if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    f = 1
    for i in range(1, n + 1):
        f = f * i
    print("Factorial:", f)

# Q12
n = int(input("How many Fibonacci terms: "))
a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()

# Q13
n = int(input("Enter a number to check prime: "))
prime = n > 1
for i in range(2, int(math.sqrt(max(n, 0))) + 1):
    if n % i == 0:
        prime = False
        break
if prime:
    print("Prime")
else:
    print("Not prime")

# Q14
text = input("Enter a string: ").lower()
if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")

# Q15
nums = []
for x in input("Enter numbers separated by space: ").split():
    nums.append(float(x))
if len(nums) == 0:
    print("List is empty")
else:
    print("Largest:", max(nums))
    print("Smallest:", min(nums))
    print("Sum:", sum(nums))
    print("Average:", sum(nums) / len(nums))

age = int(input("Enter age: "))
day_type = input("Enter day type (weekday/weekend): ")
student = input("Are you a student? (yes/no): ")
if age < 6:
    price = 0
elif day_type == "weekend":
    price = 500
else:
    if student == "yes":
        price = 250
    else:
        price = 350
print(f"Ticket price: {price}")




a = float(input("Enter length of side a: "))
b = float(input("Enter length of side b: "))
c = float(input("Enter length of side c: "))

if (a + b <= c) or (a + c <= b) or (b + c <= a):
    print("Not a triangle")
elif a == b == c:
    print("Equilateral")
elif a == b or b == c or a == c:
    print("Isosceles")
else:
    print("Scalene")




a = float(input("a: "))
op = input("op: ")
b = float(input("b: "))
if op in ["/", "//", "%"] and b == 0:
    print("Cannot divide by zero")
elif op == "+":
    res = a + b
elif op == "-":
    res = a - b
elif op == "*":
    res = a * b
elif op == "/":
    res = a / b
elif op == "//":
     res = a // b
elif op == "%":
    res = a % b
elif op == "**":
    res = a ** b
else:
     res = None
print(f"Unknown operator: {op}")
if res is not None:
    display_res = int(res) if res == int(res) else res
    display_a = int(a) if a == int(a) else a
    display_b = int(b) if b == int(b) else b
    print(f"{display_a} {op} {display_b} = {display_res}")

num = float(input("Enter number: "))
if num > 0:
    print("positive")
elif num < 0:
    print("negative")
else:
    print("zero")

temp = float(input("Enter temperature: "))
if temp < 0:
    print("coat")
elif temp <= 15:
    print("jacket")
elif temp <= 25:
    print("t-shirt")
else:
    print("stay in the shade")

day = int(input("Enter day number (1-7): "))
days = {1: "Monday", 2: "Tuesday", 3: "Wednesday", 4: "Thursday", 5: "Friday", 6: "Saturday", 7: "Sunday"}
print(days.get(day, "Invalid day"))

day = int(input())
if day==1:
    print('Monday')
elif day ==2:
    print('Tuesday')
elif day ==3:
    print('Wednesday')
elif day ==4:
    print('Thursday')
elif day ==5:
    print('Friday')
elif day==6:
    print('Saturday')
elif day ==7:
    print('Sunday')
else:
    print('Invalid day')

# 4. Two words -> length comparison
w1 = input("Word 1: ")
w2 = input("Word 2: ")
if len(w1) > len(w2):
    print(f"'{w1}' is longer")
elif len(2) > len(w1):
    print(f"'{w2}' is longer")
else:
    print("same length")


status = "Adult" if age >= 18 else "Minor"

is_even = True if num % 2 == 0 else False

max_val = a if a > b else b

import math


weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))
bmi = weight / (height ** 2)

if bmi < 18.5:
    category = "underweight"
elif bmi < 25:
    category = "normal"
elif bmi < 30:
    category = "overweight"
else:
    category = "obese"
print(f"BMI: {bmi:.1f} ({category})")

kwh = float(input("kWh used: "))
if kwh <= 100:
    bill = kwh * 5.0
elif kwh <= 300:
    bill = (100 * 5.0) + ((kwh - 100) * 6.5)
else:
    bill = (100 * 5.0) + (200 * 6.5) + ((kwh - 300) * 8.0)
print(f"Total bill: {bill}")


a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))

disc = b**2 - 4*a*c

if disc > 0:
    x1 = (-b + math.sqrt(disc)) / (2*a)
    x2 = (-b - math.sqrt(disc)) / (2*a)
    print(f"Two roots: {x1} and {x2}")
elif disc == 0:
    x = -b / (2*a)
    print(f"One root: {x}")
else:
    print("no real roots")

age = int(input("Age: "))
has_id = input("Has ID (yes/no): ").lower() == "yes"
has_membership = input("Has Membership (yes/no): ").lower() == "yes"
money = float(input("Money amount: "))

if not has_id:
    print("Access Denied: No ID provided.")
elif age < 18:
    print("Access Denied: Underage entry restricted.")
elif has_membership and money >= 20:
    print("VIP Access Granted: Welcome back, premium guest!")
elif money >= 50:
    print("Access Granted: Standard ticket purchased.")
else:
    print("Access Denied: Insufficient funds.")


p1 = input("Player 1 move (rock/paper/scissors): ").lower()
p2 = input("Player 2 move (rock/paper/scissors): ").lower()

valid_moves = ["rock", "paper", "scissors"]

if p1 not in valid_moves or p2 not in valid_moves:
    print("Invalid move! Choose rock, paper, or scissors.")
elif p1 == p2:
    print("Draw")
elif (p1 == "rock" and p2 == "scissors") or \
(p1 == "paper" and p2 == "rock") or \
(p1 == "scissors" and p2 == "paper"):
    print("Player 1 wins!")
else:
    print("Player 2 wins!")
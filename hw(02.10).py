# balance = 1000
# tries = 0
# logged_in = False
#
# while tries < 3:
#     pin = input("PIN: ").strip()
#     if pin == "1234":
#         print("Welcome!")
#         logged_in = True
#         break
#     tries += 1
#     left = 3 - tries
#     if left > 0:
#         print(f"Wrong PIN, {left} tries left")
#
# if not logged_in:
#     print("Card blocked")
# else:
#     ops = 0
#     while True:
#         print("1 - balance, 2 - withdraw, 3 - deposit, 0 - exit")
#         choice = input("> ").strip()
#         if choice == "1":
#             print(f"Balance: {balance}")
#             ops += 1
#         elif choice == "2":
#             amount = int(input("Amount: "))
#             if amount > 500:
#                 print("Max 500 per withdrawal")
#                 continue
#             if amount <= 0 or amount % 100 != 0:
#                 print("Multiples of 100 only")
#                 continue
#             if amount > balance:
#                 print("Insufficient funds")
#                 continue
#             balance -= amount
#             ops += 1
#             print(f"Dispensed {amount}. Balance: {balance}")
#         elif choice == "3":
#             amount = int(input("Deposit amount: "))
#             if amount <= 0:
#                 print("Invalid amount")
#                 continue
#             balance += amount
#             ops += 1
#             print(f"Deposited {amount}. Balance: {balance}")
#         elif choice == "0":
#             print(f"Bye. {ops} operations, final balance {balance}")
#             break
#         else:
#             print("Unknown option")
#
# n = 2
# while n <= 50:
#     print(n, end=" ")
#     n += 2
# print()
#
# n = int(input("n: "))
# if n < 0:
#     print("Invalid n")
# else:
#     fact = 1
#     i = 1
#     while i <= n:
#         fact *= i
#         i += 1
#     print(fact)
#
# num = int(input("Number: "))
# temp = abs(num)
# rev = 0
# while temp > 0:
#     rev = rev * 10 + temp % 10
#     temp //= 10
# if num < 0:
#     rev = -rev
# print(rev)
#
# i = 1
# count = 0
# while i * i < 500:
#     print(i * i)
#     count += 1
#     i += 1
# print(count)
#
# count = 0
# largest = None
# while True:
#     x = int(input("Number: "))
#     if x < 0:
#         break
#     count += 1
#     if largest is None or x > largest:
#         largest = x
# print(count, largest)
#
# deposit = float(input("Monthly deposit: "))
# rate = float(input("Annual interest %: "))
# target = float(input("Target: "))
# balance = 0.0
# months = 0
# while balance < target:
#     balance = balance * (1 + rate / 100 / 12) + deposit
#     months += 1
# print(months, f"{balance:.2f}")
#
# n = int(input("n: "))
# steps = 0
# while n != 1:
#     if n % 2 == 0:
#         n //= 2
#     else:
#         n = 3 * n + 1
#     steps += 1
# print(steps)
#
# secret = "secret123"
# attempts = 0
# unlocked = False
# while attempts < 5:
#     pwd = input("Password: ")
#     if pwd == secret:
#         unlocked = True
#         break
#     attempts += 1
# if unlocked:
#     print("Access granted")
# else:
#     print("Locked out")
#
# while True:
#     item = input("Item (cola/chips/water/exit): ").strip().lower()
#     if item == "exit":
#         break
#     if item == "cola":
#         price = 7
#     elif item == "chips":
#         price = 5
#     elif item == "water":
#         price = 3
#     else:
#         print("Unknown item")
#         continue
#
#     inserted = 0
#     while inserted < price:
#         coin = input("Insert coin (1/2/5/10): ").strip()
#         if coin in ("1", "2", "5", "10"):
#             inserted += int(coin)
#         else:
#             print("Invalid coin")
#
#     print(f"Dispensed {item}. Change: {inserted - price}")
#
# n = 1
# while n <= 5:
#     print(n)
#
# n = 1
# while n <= 5:
#     n -= 1
#
# n = 0
# while n != 10:
#     n += 3
#
# n = 0
# while n < 10:
#     if n % 2 == 0:
#         continue
#     n += 1

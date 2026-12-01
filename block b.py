# for p in range(2, 98):
#     p_is_prime = True
#     for d in range(2, p):
#         if p % d == 0:
#             p_is_prime = False
#             break
#     if p_is_prime:
#         next_p = p + 2
#         next_p_is_prime = True
#         for d in range(2, next_p):
#             if next_p % d == 0:
#                 next_p_is_prime = False
#                 break
#
#         if next_p_is_prime:
#             print(f"({p}, {next_p})")

# n = int(input())
#
# for row in range(1, n + 1):
#     print("  " * (n - row), end="")
#     for i in range(1, row + 1):
#         print(i, end=" ")
#     for i in range(row - 1, 0, -1):
#         print(i, end=" ")
#
#     print()

# #21
a = {"Mon": ["Math"], "Tue": ["Python"]}
b = {k: v.copy() for k, v in a.items()}
day, subject = input().split()
b[day].append(subject)
print(a)
print(b)
#
# n = int(input())
# for i in range(1,n+1):
#     print(i*'*')
#
# for i in range(n,0,-1):
#     print(i*'*')
#
#
# n = int(input())
# for k in range(1,n+1):
#     spaces = n - k
#     stars = 2*k - 1
#     print(' '*spaces ,stars*'*')
#
# n = int(input())
# for r in range(n):
#     for c in range(n):
#         if r==0 or r == n-1 or c==0 or c==n-1:
#             print('*',end='')
#         else:
#             print(' ',end='')
#     print()
#
# n = int(input())
# for i in range(1,n+1):
#     if i==1 or i==n:
#         print('*'*n)
#     else:
#         print('*'+" "*(n-2)+'*')

# rows = int(input("Enter the number of rows: "))
# k = 0
# for i in range(1,rows+1):
#     for space in range(1,(rows-i)+1):
#         print(" ", end="")
#     while k!=(2*i-1):
#         print('*', end="")
#         k = k+1
#     k = 0
#     print()




# for i in range(1, 21):
#     if i % 3 == 0:
#         print("Fizz")
#     else:
#         print(i)
#
# n = int(input("n: "))
# total_sq = 0
# for i in range(1, n + 1):
#     total_sq += i * i
# formula_sq = n * (n + 1) * (2 * n + 1) // 6
# print("Loop sum:", total_sq, "Formula:", formula_sq, "Equal:", total_sq == formula_sq)
#
# word = input("Word: ")
# reversed_word = ""
# for idx in range(len(word) - 1, -1, -1):
#     reversed_word += word[idx]
# print(reversed_word)
#
# sentence = input("Sentence: ")
# letter = input("Letter: ").lower()
# count = 0
# for ch in sentence.lower():
#     if ch == letter:
#         count += 1
# print(count)
#
# for r in range(4):
#     for c in range(6):
#         print("#", end="")
#     print()
#
# print()
#
# for r in range(4):
#     for c in range(6):
#         if r == 0 or r == 3 or c == 0 or c == 5:
#             print("#", end="")
#         else:
#             print(" ", end="")
#     print()
#
#
# n = int(input("n (>= 2): "))
# divisor = None
# for d in range(2, n):
#     if n % d == 0:
#         divisor = d
#         break
# if divisor is None:
#     print("prime")
# else:
#     print(f"not prime (divisor: {divisor})")
#
# w = input("Word for palindrome check: ")
# is_palindrome = True
# for i in range(len(w) // 2):
#     if w[i] != w[len(w) - 1 - i]:
#         is_palindrome = False
#         break
# print("Palindrome:", is_palindrome)
#
# s = input("String for run-length summary: ")
# if s:
#     curr = s[0]
#     run_len = 1
#     parts = []
#     for ch in s[1:]:
#         if ch == curr:
#             run_len += 1
#         else:
#             parts.append(f"{curr}{run_len}")
#             curr = ch
#             run_len = 1
#     parts.append(f"{curr}{run_len}")
#     print(" ".join(parts))
#
#
# import random
#
# score = 0
# for _ in range(10):
#     a = random.randint(2, 12)
#     b = random.randint(2, 12)
#     ans = int(input(f"{a} x {b} = "))
#     if ans == a * b:
#         score += 1
# print(f"Score: {score}/10 " + "*" * score)

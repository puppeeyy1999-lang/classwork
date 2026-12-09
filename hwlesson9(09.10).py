# n = int(input())
# for i in range(2,n):
#     if n%i==0:
#         print(n,'is not prime')
#         break
# else:
#     print(n, 'is prime')
# n = int(input())
# kprim = 0
# for x in range(2,n+1):
#     for d in range(2,x):
#         if x%d==0:
#             break
#     else:
#         kprim += 1
# print(kprim)
# z = int(input())
# d = 2
# res = []
# while z>1:
#     while z%d==0:
#         res.append(d)
#         z = z//d
#     d+=1
# print(*res)
# import random
# secret = random.randint(1,100)
# guesses = 7
# k = 0
# for i in range(guesses):
#      a = int(input())
#      k +=1
#      if a == secret:
#          print("correct, you won")
#          print(f'Attempts required:{guesses-k}')
#          break
#      elif a>secret:
#          print('lower')
#          print(f'Attempts remaining:{guesses-k}')
#      elif a<secret:
#          print('higher')
#          print(f'Attempts remaining:{guesses - k}')
# else:
#     print('You lost, it was', secret)

# tries = 7
# lower = 1
# higher = 100
# while tries > 0:
#     tries -=1
#     p = (lower + higher) // 2
#     print(f'Is it {(lower + higher) // 2}')
#     z = input('low/high/yes').lower().strip()
#     if z == 'low':
#         higher = p
#     elif z == 'high':
#         lower = p
#     elif z == 'yes':
#         print('ai bot won ezzzz')
#         break


# tries = 7
# lower = 1
# higher = 100
# games = 0
# res = []
# k = 0
# while True:
#     while tries > 0:
#         tries -= 1
#         p = (lower + higher) // 2
#         print(f'Is it {(lower + higher) // 2}')
#         z = input('low/high/yes').lower().strip()
#         if z == 'low':
#             higher = p
#             k+=1
#         elif z == 'high':
#             lower = p
#             k+=1
#         elif z == 'yes':
#             k+=1
#             res.append(k)
#             print('ai bot won ezzzz')
#             break
#     games +=1
#     maxi = max(res)
#     print(f'Best:{maxi} tries in {games} games')
#     p = input('wanna play again?').lower().strip()
#     if p == 'no':
#         break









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



# import random
#
# secret = []
# while len(secret) < 3:
#     num = random.randint(1, 10)
#     if num not in secret:
#         secret.append(num)
#
#
# player = []
# print("Enter 3 different numbers from 1 to 10:")
# while len(player) < 3:
#     val = int(input(f"Your guess {len(player) + 1}: "))
#     if 1 <= val <= 10 and val not in player:
#         player.append(val)
#     else:
#         print("Error! Number must be between 1 and 10 and cannot repeat.")
#
#
# matches = 0
# for p in player:
#     if p in secret:
#         matches += 1
#
# print("\nLottery Results:")
# print("Drawn numbers:", secret)
# print("Your numbers:", player)
# print(f"Number of matches: {matches}")

# secret_word = "python"
# guessed_letters = []
# tries = 6
#
# print("Welcome to Hangman-lite!")
#
# while tries > 0:
#     display = ""
#     won = True
#     for ch in secret_word:
#         if ch in guessed_letters:
#             display += ch + " "
#         else:
#             display += "_ "
#             won = False
#
#     print("\nWord:", display)
#
#     if won:
#         print("Congratulations! You guessed the entire word!")
#         break
#
#     guess = input("Enter a letter: ").lower()
#
#     if guess in guessed_letters:
#         print("You already guessed this letter before.")
#         continue
#
#     guessed_letters.append(guess)
#
#     if guess not in secret_word:
#         tries -= 1
#         print(f"No such letter! Remaining tries: {tries}")
#     else:
#         print("Correct, that letter is in the word!")
#
# if tries == 0:
#     print(f"\nYou lost! The secret word was: {secret_word}")
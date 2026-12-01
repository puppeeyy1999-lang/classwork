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




tries = 7
lower = 1
higher = 100
games = 0
res = []
k = 0
while True:
    while tries > 0:
        tries -= 1
        p = (lower + higher) // 2
        print(f'Is it {(lower + higher) // 2}')
        z = input('low/high/yes').lower().strip()
        if z == 'low':
            higher = p
            k+=1
        elif z == 'high':
            lower = p
            k+=1
        elif z == 'yes':
            k+=1
            res.append(k)
            print('ai bot won ezzzz')
            break
    games +=1
    maxi = max(res)
    print(f'Best:{maxi} tries in {games} games')
    p = input('wanna play again?').lower().strip()
    if p == 'no':
        break




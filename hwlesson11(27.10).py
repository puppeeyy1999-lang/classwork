# a = input('enter your sentence: ').strip()
# a = a[0].upper() + a[1:]
# if a.endswith('.'):
#     print(a)
# else:
#     print(a + '.')
# k = 0
# res = 'aeiou'
# for x in a:
#     if x in res:
#         k+=1
# print(f'Words:{len(a.split())} Vowels:{k} "text" at:{a.find('text')}')

# b = input('Enter your sentence').split()
# maxi = 0
# word = ''
# res = []
# for w in b:
#     capitalize = w[0].upper() + w[1:]
#     if w != b[-1]:
#         print(capitalize,end='-')
#     else:
#         print(capitalize)
#     if len(w)>maxi:
#         maxi = len(w)
#         word = w
# print(f'The longest word is {word} and its length is {maxi}'
# import string
# alphabet = string.ascii_lowercase
# print(alphabet)
# k = int(input('your shift'))
# word = input().strip()
# for c in word:
#     if alphabet.find(c) == -1:
#         print(c, end='')
#     else:
#         i = alphabet.find(c)
#         print(alphabet[(i+k)%26], end='')

# fullname = input('Your full name: ').split()
# email = input('Your email: ')
# login = fullname[0][0].lower() + '.' + fullname[1].lower()
# print(f'Login:{login}')
# if email.count('@') == 1 and '@' != email[0]:
#     if email[(email.find('@'))+1:].count('.') > 0:
#         if not email.endswith('.') and email == email.strip():
#             print(f'Email valid: True')
#             print(f'Domain:{email[email.find('@') + 1:]}')
# else:
#     print(f'Email valid: False')

# z = str(input())
# print(z[0] + z[-1])
# print(z[1:len(z)-1])
# print('palindrome' if z == z[::-1] else 'not a palindrome')

# z = ' Hello big world'
# z = z.strip().lower().replace(' ', '_')
# print(z)

# z = input().split('.')
# print('-'.join(z[::-1]))


# words = input().split()
# k = 0
# res = []
# for w in words:
#     if w[0] in 'aeiouAEIOU':
#         res.append(w)
# print(' '.join(res[::-1]))

# sentence = input("Enter a string: ")
# sub = input("Enter substring to find: ")
# positions = []
# start = 0
# while True:
#     pos = sentence.find(sub, start)
#     if pos == -1:
#         break
#     positions.append(pos)
#     start = pos + 1
# print("Positions:", positions)
# print("Total occurrences:", len(positions))

# #11.7
# line = input("Record: ")
# parts = line.split(";")
# raw_name  = parts[0]
# raw_email = parts[1]
# raw_phone = parts[2]
#
# name = raw_name.strip().title()
#
#
# email = raw_email.strip().lower()
# email_valid = (
#     email.count("@") == 1
#     and email.find("@") > 0
#     and "." in email[email.find("@") + 1:]
#     and not email.endswith(".")
#     and " " not in email
# )
# phone = raw_phone.strip().replace(" ", "").replace("-", "")
# digit_count = 0
# for ch in phone:
#     if ch.isdigit():
#         digit_count += 1
#
# name_parts = name.lower().split()
# login = name_parts[0][0] + "." + name_parts[-1]
#
# print("Name:", name)
# print("Email:", email, "| valid:", email_valid)
# print("Phone:", phone, "| digits:", digit_count)
# print("Login:", login)
#
# if email_valid:
#     print("Domain:", email[email.find("@") + 1:])
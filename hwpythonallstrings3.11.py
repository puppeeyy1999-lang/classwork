# a = input()
# a = a.replace(',',' ')
# print(a)
# a = a.split()
# print(len(a))
# print('|'.join(a))


# a = input().replace(' ', '')
# b = input()
# c = input()
# print(a.find(b))
# print(a.replace(b, c))


# a = input().split(';')
# for x in a:
#     x = x.replace('=',':').replace('_',' ').strip()
#     print(x)

# n = str(input())
# k = int(input())
# print(n[k:]+n[:k])

# a = input().split('@')
# for x in a:
#     print(x)

#
# a = input()
# k = int(input())
# z = a[:k] + '*' * (len(a) - len(a[:k]) - len(a[-k:])) + a[-k:]
# print(z)


# a = input()
# b = input().split()
# k = 0
# for x in b:
#     if a in x:
#         k+=1
# print(k)


# a = input()
# print(a[a.find('[')+1:a.find(']')])
# print(a)

# a = input()
# while '[' in a:
#     a = a[:a.find('[')] + a[a.find(']')+1:]
# print(a)

# a = input()
# b = input()
# z = len(min(a,b))
# res = []
# for i in range(z):
#     if a[i] == b[i]:
#         res.append(a[i])
# print(''.join(res))

# a = input().split()
# res = []
# maxi  = 0
# for x in a:
#     res.append(x)
# for y in res:
#     if res.count(y) > maxi:
#         maxi = res.count(y)
# print(maxi)

# a = input()
# k = 1
# for i in range(len(a)-1):
#     if a[i] == a[i+1]:
#         k +=1
#     else:
#         print(f'{a[i]}{k}',end='')
#         k = 1
# print(f'{a[-1]}{k}')

a = input()
b = input()
z = ''
res = []
maxi = 0
for i in range(len(a)):
    for j in range(len(a)):
        res.append(a[i:j+1])
pes = list(set(res))
for x in pes:
    if x in b and len(x) > maxi:
        maxi = len(x)
        z = x
print(z)




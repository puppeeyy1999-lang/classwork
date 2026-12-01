# n = int(input())
# a = [int(i) for i in input().split()]
# res = [int(i) for i in input().split()]
# i,x,y = res[0],res[1],res[2]
# b = a
# c = a.copy()
# b[i] = x
# b.append(y)
# print(b)
# print(c)
# print(a is b)

# n = int(input())
# res = [int(i) for i in input().split()]
# pes = [i*i for i in res if i>0 and i%2==0]
# print(pes)


# n = int(input())
# res = [int(i) for i in input().split()]
# pes = [0 if x<0 else x for x in res]
# sweet = [x for x in pes if x!=0]
# zeus = []
# for x in sweet:
#     if x not in zeus:
#         zeus.append(x)
# print(pes)
# print(zeus)
# zeus.sort()
# print(zeus)
# print(res)

# n = int(input())
# res = [int(i) for i in input().split()]
# z = int(input())
# pes = [x for x in res if x!=z]
# print(pes)

# n = int(input())
# res = [int(i) for i in input().split()]
# cur = [res[0]]
# maxi = [res[0]]
# for i in range(1, n):
#     if res[i-1] < res[i]:
#         cur.append(res[i])
#     else:
#         if len(cur) > len(maxi):
#             maxi = cur
#         cur = [res[i]]
# print(maxi)


# n = int(input())
# res = [int(i) for i in input().split()]
# pes = []
# k = 1
# ges = []
# for i in range(len(res)-1):
#     if res[i] == res[i+1]:
#         k+=1
#     else:
#         pes.append(res[i])
#         ges.append(k)
#         k = 1
# pes.append(res[-1])
# ges.append(k)
# print(pes)
# print(ges)

# n = int(input())
# res = [int(i) for i in input().split()]
# pes = [x for x in res if x < 0]
# zeus = [x for x in res if x == 0]
# a = [x for x in res if x > 0]
# pes.extend(zeus)
# pes.extend(a)
# print(pes)

res = []
a = [int(i) for i in input().split()]
n, k = a[0], a[1]
b = 0
for i in range(1,n + 1):
    res.append(i)
while len(res)!=1:
    t = res.pop(0)
    b+=1
    res.append(t)
    if b == k:
        res.pop(0)
        b = 0
print(res)


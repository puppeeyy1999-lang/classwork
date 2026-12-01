# r = [int(i) for i in input().split()]
# n, m = r[0], r[1]
# res = [[0 for x in range(m)] for x in range(n)]
# z = [1, 2, 3, 4, 5]
# for i in range(n):
#     if i > 0:
#         z.pop(0)
#         z.append(z.pop(0))
#     for j in range(m):
#         res[i][j] = z[j]
# for row in res:
#     print(*row)
z = [1,2,3]
t = z.pop(0)
z.append(t)
print(z)
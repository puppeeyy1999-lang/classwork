n = int(input())
dict = {}
for _ in range(n):
    z = input().split()
    if z[0] not in dict:
        dict[z[0]] = [int(z[1]), 1]
    else:
        dict[z[0]] = [dict[z[0]][0] + int(z[1]), dict[z[0]][1] + 1]
for k, v in dict.items():
    print(k,v)
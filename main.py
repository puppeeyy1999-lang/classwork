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

rows = int(input("Enter the number of rows: "))
k = 0
for i in range(1,rows+1):
    for space in range(1,(rows-i)+1):
        print(" ", end="")
    while k!=(2*i-1):
        print('*', end="")
        k = k+1
    k = 0
    print()

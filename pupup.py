n = 5
print("   ", end="")
for c in range(1, n + 1):
    print(f"{c:3}", end="")
print()

for r in range(1, n + 1):
    print(f"{r:3}", end="")
    for c in range(1, n + 1):
        print(f"{r + c:3}", end="")
    print()

n = int(input())
for row in range(1, n + 1):
    for k in range(1, row + 1):
        print(k, end=" ")
    print()

while True:
    n = int(input())
    if n == 0:
        break

    if n < 2:
        continue

    found = 0
    for d in range(2, n):
        if n % d == 0:
            found = d
            break

    if found == 0:
        print(n, "is prime")
    else:
        print(n, f"is not prime divisible by {found}")
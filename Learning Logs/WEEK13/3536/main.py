"""IS PRIME_LARGE"""
n = int(input())
check = True

if n < 2:
    check = False
else:
    for i in range(2, int(n ** 0.5) + 1):
        if not n % i:
            check = False
            break

if check:
    print("YES")
else:
    print("NO")

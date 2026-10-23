"""CALCULATOR V2"""
n = int(input())

if n == 1:
    print(1)
else:
    digit = 0
    powerten = 1
    while powerten <= n:
        count = n - powerten + 1
        digit += count
        powerten *= 10
    total = digit + n
    print(total)

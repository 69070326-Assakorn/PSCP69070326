"""MISSING NUMBER"""
n = int(input())
a = []

x = int(input())
while x:
    a.append(x)
    x = int(input())
for i in range(1, n + 1):
    if i not in a:
        print(i)

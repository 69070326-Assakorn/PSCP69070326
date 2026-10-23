"""COKEV2"""
a = int(input())
b = int(input())
c = int(input())
d = int(input())

if not b or not d:
    price = d * a
else:
    PRO = (d - 1) // b
    FULL = d - PRO
    price = (FULL * a) + (PRO * c)
print(price)

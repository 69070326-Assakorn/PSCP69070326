"""SQFREE"""
n = int(input())
nope = set()
numcheck = 2

while numcheck * numcheck <= n:
    ok = True
    for i in range (2, int(numcheck ** 0.5) + 1):
        if not numcheck % i:
            ok = False
            break
    if ok:
        for x in range(numcheck * numcheck, n + 1, numcheck * numcheck):
            nope.add(x)
    numcheck += 1
print(n - len(nope))

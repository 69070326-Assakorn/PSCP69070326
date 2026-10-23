"""SIEVE OF ERATOSTHENES"""
n = int(input())

if n < 2:
    print("No")
else:
    prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if not n % i:
            prime = False
            break
    if prime:
        print("Yes")
        for x in range(2, n + 1):
            is_prime = True
            for i in range(2, int(x ** 0.5) + 1):
                if not x % i:
                    is_prime = False
                    break
            if is_prime:
                print(x, end=" ")
    else:
        print("No")

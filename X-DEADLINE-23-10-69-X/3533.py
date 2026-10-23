"""HORIZONTAL HISTOGRAM"""
text = input()
x = {}

for char in text:
    if char.isalpha():
        x[char] = x.get(char, 0) + 1
for char in sorted(x, key=lambda x: (x.isupper(), x)):
    n = x[char]
    BAR = "-" * 5 + "|"
    result = BAR * (n // 5)
    result += "-" * (n % 5)
    if n > 0 and not n % 5:
        result = result[:-1]
    print(char, ":", result)

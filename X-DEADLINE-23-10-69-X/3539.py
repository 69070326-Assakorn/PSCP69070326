"""IPHONE 13 AGAIN"""
iphone = input()
capacity, unit = input().split()
capacity = int(capacity)

if unit == "TB":
    capacity *= 1024

prices = {
    "iPhone 13 mini": {128: 25900, 256: 29900, 512: 37900},
    "iPhone 13": {128: 29900, 256: 33900, 512: 41900},
    "iPhone 13 Pro": {128: 38900, 256: 42900, 512: 50900, 1024: 58900},
    "iPhone 13 Pro Max": {128: 42900, 256: 46900, 512: 54900, 1024: 62900}
}

if iphone in prices and capacity in prices[iphone]:
    print(prices[iphone][capacity])
else:
    print("Not Available")

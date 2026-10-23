"""WAREHOUSE MANAGEMENT SYSTEM"""

stock = {}

while True:
    line = input().strip()
    if line == "END":
        break
    parts = line.split()
    cmd = parts[0]

    if cmd == "ADD":
        item, amount = parts[1], int(parts[2])
        stock[item] = stock.get(item, 0) + amount

    elif cmd == "REMOVE":
        item, amount = parts[1], int(parts[2])

        if stock.get(item, 0) >= amount:
            stock[item] -= amount
        else:
            stock[item] = 0
            print(f"Not enough stock for {item}")

    elif cmd == "CHECK":
        low = sorted(item for item, amount in stock.items() if amount < 5)

        if low:
            print(*low, sep="\n")
        else:
            print("All stocks are sufficient")

    elif cmd == "REPORT":
        for item, amount in sorted(stock.items()):
            print(f"{item}: {amount}")

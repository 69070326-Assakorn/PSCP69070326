"""IMPOSTOR"""
players = {}
dead = {}

while True:
    line = input()
    if line == "Start":
        break
    name, role = line.strip("{}").replace('"', '').split(":")
    players[name.strip()] = role.strip().strip("'")

while True:
    name = input()
    if name == "End":
        break
    if name in players:
        dead[name] = players.pop(name)

count = 0

for role in players.values():
    if role == "Impostor":
        count += 1
print(count, "Impostor Remains")
print("***Alive***")

for name in sorted(players):
    print(name, ":", players[name])
print("***Dead***")

for name in sorted(dead):
    print(name, ":", dead[name])

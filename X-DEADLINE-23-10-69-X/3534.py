"""FILTER"""
import ast
DICT = ast.literal_eval(input())
score = float(input())
found = False

for k, v in sorted(DICT.items()):
    if v >= score:
        print(f"{k}\t{v:.2f}")
        found = True
if not found:
    print("Nope")

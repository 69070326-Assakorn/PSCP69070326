"""B-FULLY PAIR?"""
text = input()
answer = []

for letter in text:
    count = text.count(letter)
    if count % 2 == 1 and letter not in answer:
        answer.append(letter)

if not answer:
    print("fully paired")
else:
    print("".join(answer))

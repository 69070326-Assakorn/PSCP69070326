"""CAESARV2"""
text = input()

common = {
    "what", "when", "why", "which", "this", "there",
    "where", "the", "is", "am", "are", "you", "we",
    "they", "he", "she", "it"
}

ans = ""
MAX = -1

for shift in range(26):
    result = ""

    for c in text:
        if c.isalpha() and c.isascii():
            start = ord("A") if c.isupper() else ord("a")
            result += chr((ord(c) - start - shift) % 26 + start)
        else:
            result += c
    words = "".join(c.lower() if c.isalpha() else " " for c in result).split()
    score = sum(word in common for word in words)

    if score > MAX:
        MAX = score
        ans = result
print(ans)

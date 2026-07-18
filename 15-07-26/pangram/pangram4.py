s = "The quick brown fox jumps over the lazy dog".lower()

letters = []

for ch in s:
    if ch.isalpha() and ch not in letters:
        letters.append(ch)

print(len(letters) == 26)
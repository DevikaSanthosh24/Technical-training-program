s = "The quick brown fox jumps over the lazy dog".lower()

chset = set()

for ch in s:
    if ch.isalpha():
        chset.add(ch)

print(len(chset) == 26)
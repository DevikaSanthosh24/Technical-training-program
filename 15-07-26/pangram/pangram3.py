s = "The quick brown fox jumps over the lazy dog".lower()
freq = {}

for ch in s:
    if ch.isalpha():
        freq[ch] = 1

print(len(freq) == 26)
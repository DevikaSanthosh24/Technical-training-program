s = "The quick brown fox jumps over the lazy dog".lower()

for ch in "abcdefghijklmnopqrstuvwxyz":
    if ch not in s:
        print(False)
        break
else:
    print(True)
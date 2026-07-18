s = "The quick brown fox jumps over the lazy dog".lower()
for ch in "abcdefghijklmnopqrstuvwxyz":
    if s.count(ch) == 0:
        print(False)
        break
else:
    print(True)
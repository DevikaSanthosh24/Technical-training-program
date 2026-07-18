s = "abciiidef"
k = 3
vowels = {'a', 'e', 'i', 'o', 'u'}
count = 0
for i in range(k):
    if s[i] in vowels:
        count += 1
maxx = count
for i in range(k, len(s)):
    if s[i-k] in vowels:
        count -= 1
    if s[i] in vowels:
        count += 1
    if count > maxx:
        maxx = count
    if count == k:
        print(k)
        break
else:
    print(maxx)
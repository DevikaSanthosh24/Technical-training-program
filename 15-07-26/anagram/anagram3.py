s1 = "listen"
s2 = "silent"

if len(s1) != len(s2):
    print("False")
else:
    freq = {}

    for ch in s1:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    for ch in s2:
        if ch in freq:
            freq[ch] -= 1
        else:
            print("False")
            exit()

    if all(value == 0 for value in freq.values()):
        print("True")
    else:
        print("False")
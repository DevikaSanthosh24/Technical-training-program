s1 = "listen"
s2 = "silent"

if len(s1) != len(s2):
    print("False")
else:
    freq1 = {}
    freq2 = {}

    # Count frequency of characters in s1
    for ch in s1:
        if ch in freq1:
            freq1[ch] += 1
        else:
            freq1[ch] = 1

    # Count frequency of characters in s2
    for ch in s2:
        if ch in freq2:
            freq2[ch] += 1
        else:
            freq2[ch] = 1

    if freq1 == freq2:
        print("True")
    else:
        print("False")
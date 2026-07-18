s1 = "listen"
s2 = "silent"

if len(s1) != len(s2):
    print("False")
else:
    for ch in s1:
        if s1.count(ch) != s2.count(ch):
            print("False")
            break
    else:
        print("True")
s1 = "listen"
s2 = list("silent")

flag = True

for ch in s1:
    if ch in s2:
        s2.remove(ch)
    else:
        flag = False
        break

print(flag)
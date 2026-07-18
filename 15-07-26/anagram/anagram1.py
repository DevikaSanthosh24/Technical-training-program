s1="listen"
s2="silent"
if len(s1)!=len(s2):
    print("False")
    exit()
if sorted(s1)==sorted(s2):
    print("True")
else:
    print("False")
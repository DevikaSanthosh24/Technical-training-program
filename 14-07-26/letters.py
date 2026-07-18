str="India"
vowels="aeiouAEIOU"
vcount=0
ccount=0
for ch in str:
    if ch.isalpha():
        if ch in vowels:
            vcount+=1
        else:
            ccount+=1
print("Number of vowels in the string:",vcount)
print("Number of consonants in the string",ccount)
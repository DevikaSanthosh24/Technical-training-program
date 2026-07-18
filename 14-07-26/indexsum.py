arr=[8,7,3,4,5]
OISum=0
EISum=0
OVSum=0
EVSum=0
for i in range(0,len(arr),2):
    EISum+=arr[i]
for i in range(1,len(arr),2):
    OISum+=arr[i]
for num in arr:
    if num%2==0:
        EVSum+=num
    else:
        OVSum+=num

print("Even Index Sum:",EISum)
print("Odd Index Sum:",OISum)
print("Even Value Sum:",EVSum)
print("Odd Value Sum:",OVSum)
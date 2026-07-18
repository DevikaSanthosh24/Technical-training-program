arr=[8,12,24,36,48]
isSorted=True
for i in range(len(arr)-1):
    if arr[i]>arr[i+1]:
        isSorted=False
        break
if isSorted:
    print("Array is sorted")
else:
    print("Array is not sorted")
arr=[6,7,2,8,3]
sum=0
Min=arr[0]
Max=arr[0]
for num in arr:
    sum=sum+num
for i in range(1,len(arr)):
    if arr[i]<Min:
        Min=arr[i]
for i in range(1,len(arr)):
    if arr[i]>Max:
        Max=arr[i]
print("Sum of all elements in arr:",sum)
print("Minimum of elements in arr:",Min)
print("Maximum of elements in arr:",Max)


def greater(arr):
    n=len(arr)
    res=[-1]*n
    stack=[]
    for i in range(len(arr)-1,-1,-1):
        while stack and stack[-1]<=arr[i]:
            stack.pop()
        if stack:
            res[i]=stack[-1]
        stack.append(arr[i])
    return res
num=[2,5,4,10,8]
print(greater(num))


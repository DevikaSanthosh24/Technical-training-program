def fun(n,i):
    if i==n+1:
        return
    print(i,end=" ")
    return fun(n,i+1)
fun(5,1)

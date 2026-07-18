def paths(m,n,i,j):
    if i==m-1 or j==n-1:
        return 1
    return paths(m,n,i,j+1)+paths(m,n,i+1,j)
m=3
n=3
print("No of unique ways to reach des:",paths(m,n,0,0))
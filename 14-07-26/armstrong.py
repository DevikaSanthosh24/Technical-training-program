n=int(input("Enter a number:"))
temp=n
count=0
sum=0
while temp>0:
    count+=1
    temp=temp//10
temp=n
while temp>0:
    rem=temp%10
    sum=sum+rem**count
    temp=temp//10
if sum==n:
    print("Given number is an Armstrong number")
else:
    print("Given number is not an Armstrong number")


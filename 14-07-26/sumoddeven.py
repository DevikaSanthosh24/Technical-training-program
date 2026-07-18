n=int(input("Enter a number:"))
even_sum=0
odd_sum=0
for i in range(2,n+1,2):
    even_sum+=i      #2+4+6+8+...
print("Sum of even numbers:",even_sum)
for i in range(1,n+1,2):
    odd_sum+=i      #1+3+5+7+...
print("Sum of odd numbers:",odd_sum)












"""for i in range(1,n+1):
    if i%2==0:
        even_sum+=i
    else:
        odd_sum+=i
print("Sum of even numbers:",even_sum)
print("Sum of odd numbers:",odd_sum)"""
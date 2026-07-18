str="malayalam"
ispalindrome=True
left=0                  #0
right=len(str)-1        #5
while left<right:
    if str[left]!=str[right]:        #k!=a
        ispalindrome=False
        break
    left+=1
    right-=1
if ispalindrome:
    print("Given string is palindrome")
else:
    print("Given string is not palindrome")
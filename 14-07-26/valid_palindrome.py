str = "A man, a plan, a canal: Panama"
ispalindrome = True
left = 0
right = len(str) - 1
while left < right:
    while left < right and str[left].isalnum() == False:
        left += 1
    while left < right and str[right].isalnum() == False:
        right -= 1
    if str[left].lower() != str[right].lower():
        ispalindrome = False
        break
    left += 1
    right -= 1
print(ispalindrome)
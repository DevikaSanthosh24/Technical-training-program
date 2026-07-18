def valid(str):
    stack=[]
    pairs={')':'(',']':'[','}':'{'}
    for ch in str:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack:
                return False
            top=stack.pop()
            if top!=pairs[ch]:
                return False
    return len(stack)==0
str=input("Enter a paranthesis:")
if valid(str):
    print("Valid paranthesis")
else:
    print("No valid paranthesis")

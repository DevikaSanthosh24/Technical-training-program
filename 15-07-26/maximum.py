def maximum(*args):
    max=args[0]
    for num in args:
        if num>max:
            max=num
    return max
print(maximum(10,20))
print(maximum(15,4,87))
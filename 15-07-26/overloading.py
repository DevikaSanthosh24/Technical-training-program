def add(*args):
    sum=0
    for num in args:
        sum=sum+num
    return sum
print(add(10,20))
print(add(23,45,12))
print(add(12,23,34,45,56))
class stack:
    def __init__(self):
        self.stack=[]
    def push(self,val):
        self.stack.append(val)
    def pop(self):
        if self.isEmpty():
            print("Stack is empty.Deletion will not be done")
        else:
            self.stack.pop()
    def peek(self):
        if self.isEmpty():
            print("Stack is empty.Peek operation cannot be done")
        else:
            return self.stack[-1]
    def isEmpty(self):
        return len(self.stack)==0
    def display(self):
        print(self.stack)

s=stack()
s.push(89)
s.push(78)
s.push(69)
s.push(98)
s.display()
s.pop()
s.display()
print(s.peek())
s.pop()
print(s.isEmpty())
s.pop()
print(s.isEmpty())

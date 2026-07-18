class stack:
    def __init__(self):
        self.stack=[]
        self.min_stack=[]

    def push(self,val):
        self.stack.append(val)
        if len(self.min_stack)==0 or val<self.min_stack[-1]:
            self.min_stack.append(val) 

    def pop(self):
        if self.isEmpty():
            print("Stack is empty.Element cannot be removed")
        else:
            top=self.stack.pop()
            if top==self.min_stack[-1]:
                self.min_stack.pop()

    def peek(self):
        if self.isEmpty():
            print("Stack is empty.Top element can't be return")
            return
        else:
            self.stack[-1]

    def isEmpty(self):
        return len(self.stack)==0
    
    def getMin(self):
        return self.min_stack[-1]
    
    def display(self):
        print(self.stack)

s1=stack()
s1.push(8)
s1.push(7)   
s1.push(3)
s1.push(9)
s1.push(5)
print(s1.getMin())
s1.pop()
s1.pop()
s1.pop()
print(s1.getMin())
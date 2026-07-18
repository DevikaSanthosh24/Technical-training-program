class Node:
    def __init__(self,val):
        self.data=val
        self.next=None
class linkedlist:
    def __init__(self):
        self.head=None

    def IAB(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        new_node.next=self.head
        self.head=new_node

    def IAE(self,data):
        new_node=Node(data)
        if self.head is None:
            self.IAB(data)
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new_node

    def IAP(self,data,pos):
        new_node=Node(data)
        if pos==0:
            self.IAB(data)
            return
        temp=self.head
        for _ in range(pos-1):
            temp=temp.next
        new_node.next=temp.next
        temp.next=new_node

    def display(self):
        temp=self.head
        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print(None)
s1=linkedlist()
s1.IAB(8)
s1.IAB(1)
s1.IAB(4)
s1.IAB(6)
s1.display()
s1.IAE(9)
s1.IAE(7)
s1.display()
s1.IAP(12,3)
s1.IAP(15,1)
s1.display()
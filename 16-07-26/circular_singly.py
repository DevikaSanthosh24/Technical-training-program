class Node:
    def __init__(self, val):
        self.data = val
        self.next = None

class CircularSLL:
    def __init__(self):
        self.head = None

    # Insertion at Beginning
    def IAB(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return

        temp = self.head
        while temp.next != self.head:
            temp = temp.next

        new_node.next = self.head
        temp.next = new_node
        self.head = new_node

    # Insertion at End
    def IAE(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return

        temp = self.head
        while temp.next != self.head:
            temp = temp.next

        temp.next = new_node
        new_node.next = self.head

    # Insertion at Position
    def IAP(self, data, pos):
        if pos == 0:
            self.IAB(data)
            return

        new_node = Node(data)
        temp = self.head

        for i in range(pos - 1):
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node

    # Deletion at Beginning
    def DAB(self):
        if self.head is None:
            return

        if self.head.next == self.head:
            self.head = None
            return

        temp = self.head
        while temp.next != self.head:
            temp = temp.next

        temp.next = self.head.next
        self.head = self.head.next

    # Deletion at End
    def DAE(self):
        if self.head is None:
            return

        if self.head.next == self.head:
            self.head = None
            return

        temp = self.head

        while temp.next.next != self.head:
            temp = temp.next

        temp.next = self.head

    # Deletion at Position
    def DAP(self, pos):
        if pos == 0:
            self.DAB()
            return

        temp = self.head

        for i in range(pos - 1):
            temp = temp.next

        temp.next = temp.next.next

    # Display
    def display(self):
        if self.head is None:
            print("List is Empty")
            return

        temp = self.head
        while True:
            print(temp.data, end=" -> ")
            temp = temp.next
            if temp == self.head:
                break
        print("(Head)")


s = CircularSLL()

s.IAB(30)
s.IAB(20)
s.IAB(10)
s.display()

s.IAE(40)
s.IAE(50)
s.display()

s.IAP(25, 2)
s.display()

s.DAB()
s.display()

s.DAE()
s.display()

s.DAP(2)
s.display()
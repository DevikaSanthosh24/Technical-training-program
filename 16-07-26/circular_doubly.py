class Node:
    def __init__(self, val):
        self.data = val
        self.prev = None
        self.next = None


class CircularDLL:
    def __init__(self):
        self.head = None

    # Insertion at Beginning
    def IAB(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node
            return

        last = self.head.prev

        new_node.next = self.head
        new_node.prev = last

        last.next = new_node
        self.head.prev = new_node

        self.head = new_node

    # Insertion at End
    def IAE(self, data):
        if self.head is None:
            self.IAB(data)
            return

        new_node = Node(data)

        last = self.head.prev

        new_node.next = self.head
        new_node.prev = last

        last.next = new_node
        self.head.prev = new_node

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
        new_node.prev = temp

        temp.next.prev = new_node
        temp.next = new_node

    # Deletion at Beginning
    def DAB(self):
        if self.head is None:
            return

        if self.head.next == self.head:
            self.head = None
            return

        last = self.head.prev

        self.head = self.head.next
        self.head.prev = last
        last.next = self.head

    # Deletion at End
    def DAE(self):
        if self.head is None:
            return

        if self.head.next == self.head:
            self.head = None
            return

        last = self.head.prev
        second_last = last.prev

        second_last.next = self.head
        self.head.prev = second_last

    # Deletion at Position
    def DAP(self, pos):
        if pos == 0:
            self.DAB()
            return

        temp = self.head

        for i in range(pos):
            temp = temp.next

        temp.prev.next = temp.next
        temp.next.prev = temp.prev

    # Display
    def display(self):
        if self.head is None:
            print("List is Empty")
            return

        temp = self.head

        while True:
            print(temp.data, end=" <-> ")
            temp = temp.next
            if temp == self.head:
                break

        print("(Head)")


d = CircularDLL()

d.IAB(30)
d.IAB(20)
d.IAB(10)
d.display()

d.IAE(40)
d.IAE(50)
d.display()

d.IAP(25, 2)
d.display()

d.DAB()
d.display()

d.DAE()
d.display()

d.DAP(2)
d.display()
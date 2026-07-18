from collections import deque

class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, data):
        self.items.append(data)

    def dequeue(self):
        if self.is_empty():
            print("Queue is Empty")
            return
        return self.items.popleft()

    def front(self):
        if self.is_empty():
            print("Queue is Empty")
            return
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        print(list(self.items))

q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)

print("Queue:")
q.display()

print("Dequeued Element:", q.dequeue())

print("Front Element:", q.front())

print("Size:", q.size())

print("Queue after deletion:")
q.display()
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
    
class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
    
    def push(self,x):
        newNode = Node(x)
        self.length +=1
        if self.head is None:
            self.head  = newNode
            self.tail = newNode
        else:
            self.tail.next = newNode
            self.tail = newNode
    
    def pop(self):
        if self.head is None:
            return -1
        
        x = self.head.data
        self.head = self.head.next
        self.length -=1

        if self.head is None:
            self.tail = None
        return x

    def getFront(self):
        if self.head is None:
            return -1
        return self.head.data
     
    def size(self):
        return self.length
    
queue = Queue()
queue.push(5)
# queue.push(4)
# queue.push(3)
# queue.push(2)

print(queue.getFront())
queue.pop()
print(queue.getFront())
print(queue.size())



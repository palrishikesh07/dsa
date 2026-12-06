class Node:
    def __init__(self,data):
        self.data  = data
        self.next = None
    
class Stack:
    def __init__(self):
        self.head = None
        self.length = 0

    def push(self,x):
        self.length +=1
        if self.head == None:
            self.head = Node(x)
            return
        else:
            newNode = Node(x)
            newNode.next = self.head
            self.head = newNode
        

    def pop(self):
        if self.head == None:
            return -1
        x = self.head.data
        self.head = self.head.next
        self.length -=1
        return x
    
    def top(self):
        if self.head == None:
            return -1
        return self.head.data
    
    def size(self):
        return self.length

    def printStack(self):
      curr = self.head
      while curr!= None:
        print(curr.data, end=" ")
        curr = curr.next
      print()

    

stack = Stack()

stack.push(1)
stack.push(2)
stack.push(3)
stack.push(4)
stack.push(5)
stack.printStack()
print(stack.size())
print(stack.top())
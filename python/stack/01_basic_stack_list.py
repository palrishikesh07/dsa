class Stack:
    def __init__(self):
        self.st=[]

    def push(self,x):
        self.st.append(x)
    
    def pop(self):
        if len(self.st) == 0:
            return
        x =self.st[-1]
        self.st.pop()
        return x
        
    def top(self):
        if len(self.st) == 0:
            return
        x = self.st[-1]
        return x
        
    def size(self):
        return len(self.st)

    def printStack(self):
        for i in range(len(self.st)-1,-1,-1):
            print(self.st[i],end=" ")
        print()

stack = Stack()

stack.push(1)
stack.push(2)
stack.push(3)
stack.push(4)
stack.push(5)
stack.printStack()
print(stack.size())
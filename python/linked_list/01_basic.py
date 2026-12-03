# Linkedlist is a linear data structure where each element is a separate object.
# Each element (we will call it a node) of a list is comprising of two items - the data and a reference to the next node.
# The last node has a reference to null. The entry point into a linked list is called the head of the list. 
# It should be noted that head is not a separate node, but the reference to the first node. If the list is empty then the head is a null reference.

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

a = Node(1)
b = Node(2)
c = Node(3)

a.next = b
b.next = c

head = a
print(head.next.data)


# traverse
def printLinkedList(head):
    curr = head

    while curr!=None:
        print(curr.data,end=" ")
        curr = curr.next
    print()
printLinkedList(head)


# insertion at beginning
newNode = Node(0)
newNode.next = head
head = newNode

printLinkedList(head)

# insertion at end

newNode = Node(10)
curr = head

while curr.next != None:
    curr = curr.next;
curr.next = newNode

printLinkedList(head)

# insert at kth index
k=4

newNode = Node(5)

curr = head

for i in range(k-1):
    curr =curr.next

newNode.next = curr.next
curr.next = newNode

printLinkedList(head)


# delete first node
head = head.next
printLinkedList(head)

# delte last node
curr = head

while curr.next.next != None:
    curr =curr.next
curr.next = None

printLinkedList(head)

# delete from kth index
k=2
curr = head
for i in range(k-1):
    curr = curr.next 
curr.next  =curr.next.next
printLinkedList(head)


# type of linkedlist

class DoublyNode:
    def __init__(self,data):
        self.data  =data
        self.next = None
        self.prev = None

da= DoublyNode(5)
db= DoublyNode(3)
dc= DoublyNode(7)

da.next=db 
db.prev = da
db.next = dc 
dc.prev = db

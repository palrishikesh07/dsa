#https://leetcode.com/problems/middle-of-the-linked-list/

class ListNode:
    def __intit__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def middelware(self,head:Optional[ListNode])->Optional[ListNode]:
        curr = head

        l=0
        while curr!=None
         curr = curr.next
         l+=1

         curr = head
         for i in range(l//2):
            curr = curr.next
        
        return curr
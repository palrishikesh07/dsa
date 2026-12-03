
# https://leetcode.com/problems/remove-nth-node-from-end-of-list/
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        p1 = head
        p2 = head

        for i in range(n):
            p2=p2.next
        
        if p2 == Node:
            head = head.next
            return head
            
        while p2.next!=None:
            p2 = p2.next
            p1 = p1.next 

        p1.next = p1.next.next

        return head
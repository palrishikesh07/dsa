#https://leetcode.com/problems/reverse-linked-list/description/
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        curr = head
        prev = None
        nxt = None

        while curr!=None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = next
        return prev
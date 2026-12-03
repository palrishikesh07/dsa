# https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/

class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        #coreder cases 
        if head == None or head.next == None:
            return head

        dummy = ListNode(0, head)
        prev = dummy
        curr = head

        while curr != None:
            while curr.next != None and curr.val == curr.next.val:
                curr = curr.next
            
            if prev.next == curr:
                prev = prev.next
            else:
                prev.next = curr.next
            
            curr = curr.next
        return dummy.next
        
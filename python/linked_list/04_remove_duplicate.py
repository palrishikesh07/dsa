#https://leetcode.com/problems/remove-duplicates-from-sorted-list/submissions/2208324632/
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        #corner cases

        if head == None or head.next == None:
            return head

        curr = head
        while curr!=None and curr.next != None:
            #duplicate
            if curr.next.val == curr.val:
                curr.next = curr.next.next
            else:
                curr = curr.next

        return head
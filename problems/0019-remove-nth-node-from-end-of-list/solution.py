# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        curr = head
        count = 0

        while(curr != None):
            count += 1
            curr = curr.next
        
        pos = count - n

        if pos == 0:
            return head.next

        pres = head

        for i in range(pos - 1):
            pres = pres.next
             
        pres.next = pres.next.next

        return head


        
        

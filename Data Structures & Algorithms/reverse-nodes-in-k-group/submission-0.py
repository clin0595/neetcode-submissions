# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head):
        prev = None
        curr = head

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        return prev

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if head == None or k <= 1:
            return head
        
        modifiedHead = head
        finalList = ListNode()
        toReturn = finalList

        while modifiedHead != None:
            # Check if at least k nodes remain; if not, attach remainder as-is.
            probe = modifiedHead
            count = 0
            while probe != None and count < k:
                probe = probe.next
                count += 1
            if count < k:
                finalList.next = modifiedHead
                break

            # Copy/slice k nodes into lst (preserving your lst / lstHead style).
            lst = ListNode()
            lstHead = lst
            i = 0
            while i < k and modifiedHead != None:
                lst.next = ListNode(modifiedHead.val)
                lst = lst.next
                modifiedHead = modifiedHead.next
                i += 1

            # Reverse the k-node group starting at lstHead.next.
            groupHead = lstHead.next
            finalList.next = self.reverseList(groupHead)

            # Advance finalList to the tail of the reversed group (old groupHead).
            finalList = groupHead

        return toReturn.next

            
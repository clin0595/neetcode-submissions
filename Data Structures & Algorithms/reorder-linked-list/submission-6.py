# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# FML
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head == None or head.next == None:
            return

        # 1. Find middle and keep prevSlow so we can cut the two halves
        prevSlow = None
        slowNode = head
        fastNode = head
        while fastNode is not None and fastNode.next is not None:
            prevSlow = slowNode
            slowNode = slowNode.next
            fastNode = fastNode.next.next

        # Disconnect first half from second half
        prevSlow.next = None
        middleNode = slowNode

        # 2. Reverse the second half
        prev = None
        curr = middleNode
        while curr is not None:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        reversedList = prev
        beginningNode = head

        # 3. Alternate nodes starting after head using a separate cursor
        curr = head
        beginningNode = beginningNode.next  # head is already the first node
        i = 1  # next slot should come from reversedList

        while beginningNode is not None and reversedList is not None:
            if i % 2 == 1:
                curr.next = reversedList
                reversedList = reversedList.next
            else:
                curr.next = beginningNode
                beginningNode = beginningNode.next
            curr = curr.next
            i += 1

        # Attach any leftover node (happens on odd-length lists)
        if beginningNode is not None:
            curr.next = beginningNode
        if reversedList is not None:
            curr.next = reversedList




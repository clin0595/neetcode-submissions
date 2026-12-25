# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # reverse the list
        prev = None
        curr = head

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        reversedList = prev

        # do removal
        leftNode = reversedList
        rightNode = None
        if n == 1: # skip first element
            if leftNode.next == None:
                return leftNode.next
            else:
                reversedList = leftNode.next
                print("leftNode.val: " + str(leftNode.val))
        else:
            while n >= 0:
                print("leftNode.val: " + str(leftNode.val))   
                if n == 0:
                    rightNode = leftNode.next
                    print("rightNode.val: " + str(rightNode.val))
                n -= 1
                if n > 1:
                    leftNode = leftNode.next
            
            leftNode.next = rightNode.next

        # reverse the list again
        prev = None
        curr = reversedList

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        reReversedList = prev
        return reReversedList

    # head = [1,2,3,4], n = 2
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
# do removal
        if n == 1:
            reversedList = reversedList.next if reversedList else None
        elif n == 2:
            if reversedList and reversedList.next:
                reversedList.next = reversedList.next.next
        else:
            prev = reversedList
            steps = n - 2
            while prev and prev.next and steps > 0:
                prev = prev.next
                steps -= 1

            if steps == 0 and prev and prev.next:
                prev.next = prev.next.next


        # leftNode = reversedList
        # rightNode = None
        # if n == 1: # skip first element
        #     if leftNode.next == None:
        #         return leftNode.next
        #     else:
        #         reversedList = leftNode.next
        #         print("leftNode.val: " + str(leftNode.val))
        # else:
        #     while n >= 0:
        #         print("leftNode.val: " + str(leftNode.val))   
        #         if n == 0:
        #             rightNode = leftNode.next
        #             print("rightNode.val: " + str(rightNode.val))
        #         n -= 1
        #         if n > 1:
        #             leftNode = leftNode.next
            
        #     leftNode.next = rightNode.next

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
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 == None:
            if list2 != None:
                return list2
            else:
                return
        elif list2 == None:
            if list1 != None:
                return list1
            else:
                return

        if list1.val <= list2.val:
            curr = list1
            other = list2
        else:
            curr = list2
            other = list1

        if curr.next != None:
            curr.next = self.mergeTwoLists(curr.next, other)
            return curr
        elif other != None:
            curr.next = other
            return curr
        else:
            return curr
        
        
        # [1] [2]
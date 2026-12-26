# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, lst: Optional[ListNode]) -> Optional[ListNode]:
        # reverse it
        prev = None
        curr = lst

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        return prev

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        sum = ListNode(0, None)
        toReturn = sum
        prev = None

        if l1.val == 0:
            return l2
        elif l2.val == 0:
            return l1

        while l1 != None and l2 != None:
            sum.val = l1.val + l2.val + sum.val
            print(str(l1.val) + " + " +  str(l2.val)+ " = sum.val: " + str(sum.val))
            
            if sum.val > 9:
                sum.next = ListNode(1, None)
                print("sum.val > 9: sum.next: " + str(sum.next.val))
                sum.val = sum.val % 10
            else:
                if l1.next != None and l2.next != None:
                    sum.next = ListNode(0, None)
                
            print("sum: " + str(sum.val))
            l1 = l1.next
            l2 = l2.next
            prev = sum
            sum = sum.next

                
        while l1 != None:
            print("l1 != None: " + str(l1.val))
            sum.val = l1.val + sum.val
        
            if sum.val > 9:
                sum.next = ListNode(1, None)
                sum.val = sum.val % 10
                print("sum.val > 9: sum.next + sum.val = " + str(sum.next.val + sum.val))
            else:
                sum.next = None
            l1 = l1.next
            sum = sum.next
        
        while l2 != None:
            print("l2 != None: " + str(l2.val))
            sum.val = l2.val + sum.val
        
            if sum.val > 9:
                sum.next = ListNode(1, None)
                sum.val = sum.val % 10
                print("sum.val > 9: sum.next + sum.val = " + str(sum.next.val + sum.val))
            else:
                sum.next = ListNode(0, None)
            l2 = l2.next
            sum = sum.next
        
        return toReturn
            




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

        # CHANGED: removed early return on l1.val == 0 / l2.val == 0 because a non-zero
        # list can still start with 0 (e.g., [0, 5] + [1, 2]), and added a guard for None lists.
        # if l1.val == 0:
        #     return l2
        # elif l2.val == 0:
        #     return l1
        if l1 is None:
            return l2
        if l2 is None:
            return l1

        while l1 != None and l2 != None:
            sum.val = l1.val + l2.val + sum.val
            print(str(l1.val) + " + " +  str(l2.val)+ " = sum.val: " + str(sum.val))
            
            if sum.val > 9:
                sum.next = ListNode(1, None)
                print("sum.val > 9: sum.next: " + str(sum.next.val))
                sum.val = sum.val % 10
            else:
                # CHANGED: allocate sum.next if EITHER list still has another node,
                # otherwise sum becomes None and the tail loops crash on sum.val.
                # if l1.next != None and l2.next != None:
                #     sum.next = ListNode(0, None)
                if l1.next is not None or l2.next is not None:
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
                # CHANGED: only set sum.next = None when there is no next node; if l1.next
                # exists, pre-allocate 0 so the next iteration has a node to write into.
                # sum.next = None
                if l1.next is not None:
                    sum.next = ListNode(0, None)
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
                # CHANGED: same as l1 loop—keep a node if l2.next exists so sum isn't None.
                # sum.next = None
                if l2.next is not None:
                    sum.next = ListNode(0, None)
                else:
                    sum.next = None
            l2 = l2.next
            sum = sum.next
        
        return toReturn
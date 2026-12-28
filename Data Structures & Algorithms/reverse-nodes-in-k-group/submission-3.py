# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse(self, head) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        return prev

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # make reverse() helper function
        # check if head == None or is == 1 (return right away)
        # slice the list up
            # if the list is smaller than k, DO NOT reverse it, just leave it alone
        # apply reverse to the list of k elements
        if head == None or head.next == None or k <= 1:
            return head
        

        modifiedList = head # we modify this to remove k elements at a time
        finalList = ListNode() # the final list with all the modifications
        toReturn = finalList # we return this (will start at the beginning of finalList)
        while modifiedList != None:
            currentList = ListNode() # we add k elements to this list
            currentListHead = currentList # head of currentList
            count = 0
            while count < k and modifiedList != None: # this part should be correct
                currentList.next = ListNode(modifiedList.val) # add elem to currentList
                # print("modifiedList.val: " + str(modifiedList.val))
                currentList = currentList.next  # advanced forward
                modifiedList = modifiedList.next # advance forward
                count += 1  # add to count
            # print("count: " + str(count))
            
            if count == k:
                finalList.next = self.reverse(currentListHead.next) # add reversed list to finalList
                finalList = currentListHead.next
            else:
                # confusing part; need to read
                finalList.next = currentListHead.next
                finalList = currentList
                


        return toReturn.next



"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        headCopyDict = {}
        
        if head == None:
            return None

        origHead = head
        while head:
            elem = Node(head.val, None, None)
            headCopyDict[head] = elem
            head = head.next
        
        for h, c in headCopyDict.items():
            if h.next != None:
                headCopyDict[h].next = headCopyDict[h.next]
            else:
                headCopyDict[h].next = None

            if h.random != None:
                headCopyDict[h].random = headCopyDict[h.random]
            else:
                headCopyDict[h].random = None
            
        return headCopyDict[origHead]
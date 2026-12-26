class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        # use flyod's algorithm to detect cycles
        slow = nums[0]
        fast = nums[nums[0]]

        while fast != slow:
            slow = nums[slow]
            fast = nums[nums[fast]]
        
        secSlow = 0
        while secSlow != slow:
            slow = nums[slow]
            secSlow = nums[secSlow]

        return slow
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        nums = sorted(nums)
        # print(nums)

        for i in range(len(nums)):
            if i != len(nums) - 1:
                if nums[i] == nums[i+1]:
                    return nums[i]
        
        return -1
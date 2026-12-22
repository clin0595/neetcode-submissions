class Solution:
    def findMin(self, nums: List[int]) -> int:
        start = 0
        end = len(nums) - 1

        while start < end:
            middle = (start + end) // 2
            
            if nums[end] >= nums[middle]:
                end = middle
            else:
                start = middle + 1
        
        return nums[start]
    
    #[2,3,4,5,1]

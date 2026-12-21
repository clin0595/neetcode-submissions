class Solution:
    def search(self, nums: List[int], target: int) -> int:
        start = 0
        end = len(nums) - 1
        while start <= end:
            center = start + ((end - start) // 2)
            if nums[center] == target:
                return center
            else:
                if target < nums[center]:
                    end = center - 1
                else:
                    start = center + 1
        return -1

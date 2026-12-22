class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        smallestEatingSpeed = 1
        largestEatingSpeed = max(piles)

        start = smallestEatingSpeed
        end = largestEatingSpeed
        toReturn = 0

        while start <= end:
            k = (start + end) // 2
            totalHours = 0
            for i in range(len(piles)):
                totalHours += (piles[i] + k - 1) // k
            if totalHours <= h:
                toReturn = k
                end = k - 1
            elif totalHours > h:
                start = k + 1

        return toReturn
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # Idea: Treat each bar i as the shortest bar of a rectangle.
        # Use a monotonically increasing stack to find the nearest shorter bar on the left and right.
        # leftMost[i] and rightMost[i] store those blocking indices (-1 and n if none).
        # Shift inward by 1 in the final loop to get the inclusive width for heights[i].

        n = len(heights)
        stack = [] # strictly increasing in height

        leftMost = [-1] * n
        for i in range(n):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop() # height[i] is the current limiter

            if stack: # if stack is not empty
                leftMost[i] = stack[-1] # make left the limiting height (stack[-1])
            stack.append(i) # this is the limiting height for going this far

        stack = [] 
        rightMost = [n] * n
        for i in range(n - 1, -1, -1):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                rightMost[i] = stack[-1]
            stack.append(i)

        maxArea = 0
        for i in range(n):
            leftMost[i] += 1
            rightMost[i] -= 1
            maxArea = max(maxArea, heights[i] * (rightMost[i] - leftMost[i] + 1))
        return maxArea
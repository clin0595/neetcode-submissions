class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        start = 0
        end = len(matrix) - 1
        rowSize = len(matrix[0]) - 1

        # in this row
        while start <= end:
            middle = (start + end) // 2
            if target >= matrix[middle][0] and target <= matrix[middle][rowSize]:
                for elem in matrix[middle]:
                    if elem == target:
                        return True
                return False
            elif target > matrix[middle][rowSize]:
                start = middle + 1
            elif target < matrix[middle][0]:
                end = middle - 1
        return False


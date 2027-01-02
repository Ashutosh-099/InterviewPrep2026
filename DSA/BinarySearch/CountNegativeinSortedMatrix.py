# Link: https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix/
# Sorted Matrix in non-increasing order, count the number of negative numbers in the matrix.
class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        result = 0

        for row in grid:
            # As each row is in decreasing order
            low = 0
            high = len(row) - 1

            while low <= high:
                mid = low + (high - low) // 2
                if row[mid] < 0:
                    high = mid - 1
                else:
                    low = mid + 1
            
            result += len(row) - low
                
        
        return result
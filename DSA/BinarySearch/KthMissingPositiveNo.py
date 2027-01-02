# Link: https://leetcode.com/problems/kth-missing-positive-number/
class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        low = 0
        high = len(arr) - 1

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] - (mid + 1) >= k:
                high = mid - 1
            else:
                low = mid + 1
        
        return low + k
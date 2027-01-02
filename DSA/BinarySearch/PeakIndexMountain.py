# Link: https://leetcode.com/problems/peak-index-in-a-mountain-array/
class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        low = 0
        high = len(arr)
        n = len(arr)
        while low <= high:
            mid = low + (high - low) // 2
            ahead = (mid + 1) % n
            back = (mid + n - 1) % n

            if arr[mid] > arr[ahead] and arr[mid] > arr[back]:
                return mid
            elif arr[mid] < arr[ahead]:
                low = mid + 1
            else:
                high = mid - 1
        return -1
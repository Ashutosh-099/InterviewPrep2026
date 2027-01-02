# Link: https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/
class Solution:
    def getCurrentThreshold(self, nums:list[int], value: int) -> int:
        total = 0

        for num in nums:
            total += (num + value - 1) // value

        return total


    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        low = 1
        high = max(nums)

        while low < high:
            mid = low + (high - low) // 2

            if self.getCurrentThreshold(nums, mid) <= threshold:
                high = mid
            else:
                low = mid + 1
        
        return low
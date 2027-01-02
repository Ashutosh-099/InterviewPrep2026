# Link: https://leetcode.com/problems/split-array-largest-sum/
class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        def canSplit(largest:int) -> bool:
            subArr = 0
            count = 0

            for n in nums:
                count += n
                if count > largest:
                    subArr += 1
                    count = n
            
            return subArr + 1 <= k

        low = max(nums)
        high = sum(nums)
        result = high

        while low <= high:
            mid = low + (high - low) // 2

            if canSplit(mid):
                result = mid
                high = mid - 1
            else:
                low = mid + 1
        return result
# Link: https://leetcode.com/problems/koko-eating-bananas/
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)

        def canEatAll(value: int) -> bool:
            hours = 0

            for banana in piles:
                hours += (banana + value - 1) // value
                if hours > h:
                    return False
            return True

        while low < high:
            mid = low + (high - low) // 2

            if canEatAll(mid):
                high = mid
            else:
                low = mid + 1

        return low
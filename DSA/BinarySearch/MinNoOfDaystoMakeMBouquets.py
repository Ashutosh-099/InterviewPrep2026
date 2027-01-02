# Link: https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/
class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        low = min(bloomDay)
        high = max(bloomDay)
        result = -1

        def canMakeBouquets(day:int) -> bool:
            bou = 0
            count = 0

            for i, d in enumerate(bloomDay):
                if d <= day:
                    count += 1
                else:
                    count = 0

                if count == k:
                    bou += 1
                    count = 0
            
            # print(adjacent)
            return bou >= m
        
        # print(canMakeBouquets(6))
        while low <= high:
            mid = low + (high - low) // 2
            
            if canMakeBouquets(mid):
                result = mid
                high = mid - 1
            else:
                low = mid + 1

        return result
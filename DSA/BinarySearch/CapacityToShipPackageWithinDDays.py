# Link: https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/
class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)
        result = -1

        def canShipOnThisDay(weigh:int) -> bool:
            count = 0
            shipped = 0

            for value in weights:
                shipped += value

                if shipped > weigh:
                    count += 1
                    shipped = value

            return (count + 1) <= days

        while low <= high:
            mid = low + (high - low) // 2
            
            if canShipOnThisDay(mid):
                result = mid
                high = mid - 1
            else:
                low = mid + 1
        
        return result

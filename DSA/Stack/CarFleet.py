# Link: https://leetcode.com/problems/car-fleet/
class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)

        stack = []

        for pos, sd in cars:
            time = (target - pos) / sd

            if not stack or time > stack[-1]:
                stack.append(time)

        return len(stack)
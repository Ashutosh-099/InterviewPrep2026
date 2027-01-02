# Link: https://leetcode.com/problems/asteroid-collision/
class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []

        for rock in asteroids:
            if rock > 0:
                stack.append(rock)
            else:
                while stack and stack[-1] > 0 and stack[-1] < abs(rock):
                    stack.pop()
                
                if stack and stack[-1] == abs(rock):
                    stack.pop()
                elif stack == []:
                    stack.append(rock)
                elif stack and stack[-1] < 0:
                    stack.append(rock)
        
        return stack
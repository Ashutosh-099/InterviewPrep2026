# Link: https://leetcode.com/problems/daily-temperatures/
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        result = [0] * len(temperatures)

        for i in range(len(temperatures)-1, -1, -1):
            if stack != []:
                while stack != [] and stack[-1][0] <= temperatures[i]:
                    stack.pop()

                if stack != []:
                    result[i] = stack[-1][1] - i
                
            stack.append((temperatures[i], i))

        return result
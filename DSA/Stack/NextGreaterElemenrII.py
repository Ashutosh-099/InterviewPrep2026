# Link: https://leetcode.com/problems/next-greater-element-ii/
class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stack = nums[:]
        result = [-1] * len(nums)

        stack.reverse()
        for i in range(len(nums)-1, -1, -1):
            if stack != []:
                while stack != [] and stack[-1] <= nums[i]:
                    stack.pop()
                
                if stack != []:
                    result[i] = stack[-1]

            stack.append(nums[i])

        return result
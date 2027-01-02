# Link: https://leetcode.com/problems/validate-stack-sequences/
class Solution:
    def validateStackSequences(self, pushed: list[int], popped: list[int]) -> bool:
        stack = []

        index = 0
        for val in pushed:
            stack.append(val)

            while index < len(popped) and stack and popped[index] == stack[-1]:
                stack.pop()
                index += 1
            
        return stack == []
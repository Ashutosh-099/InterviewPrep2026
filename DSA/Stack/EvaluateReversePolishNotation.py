# Link: https://leetcode.com/problems/evaluate-reverse-polish-notation/
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        result = 0

        for value in tokens:
            if value == "+" or value == "-" or value == "*" or value == "/":
                b = stack.pop()
                a = stack.pop()

                if value == "+":
                    stack.append(a + b)
                elif value == "-":
                    stack.append(a - b)
                elif value == "*":
                    stack.append(a * b)
                elif value == "/":
                    stack.append(int(a / b))
            else:
                stack.append(int(value))
        return stack[-1]
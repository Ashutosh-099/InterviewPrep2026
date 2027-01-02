# Link: https://leetcode.com/problems/basic-calculator-ii/
class Solution:
    def calculate(self, s: str) -> int:
        currOperation = "+"
        currNo = 0
        stack = []

        for index, char in enumerate(s):
            if char.isdigit():
                currNo = (currNo * 10) + int(char)
                # print(currNo)
            if (not char.isdigit() and char != " ") or index == len(s)-1:
                if currOperation == "+":
                    stack.append(currNo)
                elif currOperation == "-":
                    stack.append(-currNo)
                elif currOperation == "*":
                    prevNo = stack.pop()
                    stack.append(currNo * prevNo)
                elif currOperation == "/":
                    prevNo = stack.pop()
                    stack.append(int(prevNo / currNo))
                # print(stack)
                currOperation = char
                currNo = 0

        result = 0
        while stack:
            result += stack.pop()

        return result
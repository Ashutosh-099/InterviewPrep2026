# Link: https://leetcode.com/problems/decode-string/
class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        result = ""

        for char in s:
            if char.isdigit():
                if stack and isinstance(stack[-1], int):
                    value = stack.pop()
                    stack.append(value * 10 + int(char))
                else:
                    stack.append(int(char))
            elif char == "]":
                value = ""
                while stack[-1] != "[":
                    value = stack.pop() + value
                # val = value[::-1]
                # Append into result
                # print(stack)
                stack.pop()
                num = stack.pop()
                output = value * num
                stack.append(output)
            else:
                stack.append(char)

        return "".join(stack)
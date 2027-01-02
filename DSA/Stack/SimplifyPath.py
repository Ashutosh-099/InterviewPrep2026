# Link: https://leetcode.com/problems/simplify-path/
class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        paths = path.split("/")

        # print(paths)

        for value in paths:
            if value == "" or value == ".":
                continue
            elif value == "..":
                if stack != []:
                    stack.pop()
            else:
                stack.append(value)

            # print(stack)

        return "/" + "/".join(stack)
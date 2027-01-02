# Link: https://leetcode.com/problems/next-greater-element-i/description/
class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        res2 = {}

        for i in range(len(nums2)-1, -1, -1):
            if stack == []:
                res2[nums2[i]] = -1
            else:
                while stack != [] and stack[-1] < nums2[i]:
                    stack.pop()
                
                if stack == []:
                    res2[nums2[i]] = -1
                else:
                    res2[nums2[i]] = stack[-1]
                
            stack.append(nums2[i])

        result = []
        for val in nums1:
            result.append(res2[val])
        return result
# Link: https://leetcode.com/problems/single-element-in-a-sorted-array/
class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        low = 0
        high = len(nums) - 1
        n = len(nums)

        while low <= high:
            mid = low + (high - low) // 2
            if mid > 0 and mid < n-1:
                if nums[mid] != nums[mid-1] and nums[mid] != nums[mid+1]:
                    return nums[mid]
                elif mid % 2 == 0:
                    if nums[mid] == nums[mid-1]:
                        high = mid - 1
                    else:
                        low = mid + 1
                else:
                    if nums[mid] == nums[mid-1]:
                        low = mid + 1
                    else:
                        high = mid - 1
            elif mid == 0 and nums[0] != nums[1]:
                return nums[mid]
            elif mid == n-1 and nums[n-1] != nums[n-2]:
                return nums[mid]

        return -1
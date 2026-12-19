class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        for i in range (len(nums)+1):
            if nums[i] == max(nums):
                return i
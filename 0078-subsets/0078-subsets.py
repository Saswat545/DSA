class Solution:
    def subsets(self, nums):
        ans = [[]]
        for i in nums: 
            ans += [a+[i] for a in ans]
        return ans
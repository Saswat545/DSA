class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s=set(nums)
        ans=0
        for n in s:
            if n-1 not in s:
                x=n
                while x in s:
                    x+=1
                ans = max(ans,x-n)
        return ans
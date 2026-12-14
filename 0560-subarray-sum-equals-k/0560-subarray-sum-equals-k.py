from collections import Counter
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        d = Counter({0: 1})
        s = ans = 0
        for n in nums:
            s += n
            ans += d[s-k]
            d[s] += 1
        return ans
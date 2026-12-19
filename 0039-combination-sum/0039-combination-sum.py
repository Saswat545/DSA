class Solution:
    def combinationSum(self, candidates, target):
        if target == 0:
            return [[]]
        return [[x] + a for i, x in enumerate(candidates)
                if x <= target
                for a in self.combinationSum(candidates[i:], target-x)]
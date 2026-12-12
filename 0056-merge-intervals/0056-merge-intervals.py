class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        res = []
        res.append(intervals[0])
        for i in range (1,len(intervals)):
            st = intervals[i][0]
            ed = intervals[i][1]
            if res[-1][-1] >= st:
                res[-1][1] = max(res[-1][1], ed)
            else:
                res.append([st, ed])
        return res
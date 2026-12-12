class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort()
        prev = points[0]
        res = len(points)

        for i in range(1, res):
            curr = points[i]

            if curr[0] <= prev[1]:
                res -= 1
                prev = [curr[0], min(prev[1], curr[1])]
            else:
                prev = curr

        return res
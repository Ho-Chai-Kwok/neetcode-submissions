class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort(key = lambda x : (x[0], x[1]))
        prevEnd = points[0][1]
        res = 1
        for start, end in points[1:]:
            if start <= prevEnd:
                prevEnd = min(prevEnd, end)
            else:
                prevEnd = end
                res += 1

        return res

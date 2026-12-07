class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        sort = sorted(intervals, key = lambda x : x[0])
        start, end = sort[0][0], sort[0][1]
        res = []
        for i in range (1,len(sort)):
            s = sort[i][0]
            e = sort[i][1]
            if s <= end:
                end = max(end,e)
            else:
                res.append([start,end])
                start = s
                end = e
        res.append([start,end])
        return res
        
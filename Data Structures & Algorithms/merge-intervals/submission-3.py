class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        max_val = max(interval[0] for interval in intervals)
        # Max_val + 1 to prevent the case where interval is (0,0)
        startToEnd = [0] * (max_val+1)
       # index : start, value : end
       
        for start, end in intervals:
            startToEnd[start] = max(end + 1, startToEnd[start])
        res= []
        have = -1
        startInterval = -1
        for i in range (len(startToEnd)):
            if startToEnd[i]!= 0:
                if startInterval == -1:
                    startInterval = i
                have = max(startToEnd[i]-1,have)
            if have == i:
                res.append([startInterval,have])
                startInterval = -1
                have = -1
        if startInterval != -1:
            res.append([startInterval,have])
        return res


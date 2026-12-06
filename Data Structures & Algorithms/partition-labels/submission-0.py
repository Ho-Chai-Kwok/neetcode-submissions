from collections import defaultdict
class Solution:

    def partitionLabels(self, s: str) -> List[int]:
 
        seen = defaultdict(int)
        for i in range (len(s)):
            seen[s[i]] = i
        
        res = []
        size, end = 0,0
        for i, c in enumerate(s):
            size += 1
            end = max(end, seen[c])

            if i == end:
                res.append(size)
                size = 0
        return res

        
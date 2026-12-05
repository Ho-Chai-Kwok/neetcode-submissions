from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        dic = defaultdict(int)
        res = 0
        most = 0
        for r in range (len(s)):
            dic[s[r]] += 1
            most = max(dic[s[r]],most)
            while (r-l+1) - most > k:
                dic[s[l]] -= 1
                l += 1
            res = max(res, r-l+1)
        return res





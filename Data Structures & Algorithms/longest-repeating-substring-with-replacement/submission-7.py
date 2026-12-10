from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        most = 0
        res = 0
        count = defaultdict(int)
        for r in range (len(s)):
            c = s[r]
            count[c] += 1
            most = max(most, count[s[r]])
            while r-l+1 >most + k:
                count[s[l]] -= 1
                l += 1
            res = max(res, r-l+1)
        return res


        
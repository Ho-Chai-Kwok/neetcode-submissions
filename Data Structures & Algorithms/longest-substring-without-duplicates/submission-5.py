class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        max_f = 0
        seen = set()
        for r in range (len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            seen.add(s[r])
            max_f = max(max_f, r-l+1)
        return max_f

        
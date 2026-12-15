class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        for i in range (len(s)):
            best = ""
            l, r = i, i
            while l >= 0 and r <= len(s)-1:
                if s[l] != s[r]:
                    break
                else:
                    if len(s[l:r+1]) > len(best):
                        best = s[l:r+1]
                    l -= 1
                    r += 1
            
            l, r = i, i+ 1
            while l >= 0 and r <= len(s)-1:
                if s[l] != s[r]:
                    break
                else:
                    if len(s[l:r+1]) > len(best):
                        best = s[l:r+1]
                    l -= 1
                    r += 1
            
            if len(best) > len(res):
                res = best
        return res
                


        
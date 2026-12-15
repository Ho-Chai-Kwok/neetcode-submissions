class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        for i in range (len(s)):
            best1 = self.helper(s,i,i)
            best2 = self.helper(s,i,i+1)
            if len(best1) > len(best2):
                best = best1
            else:
                best = best2
                
            if len(best) > len(res):
                res = best
        return res
    
    def helper(self,s,l,r):
        best = ""
        while l >= 0 and r <= len(s)-1:
            if s[l] != s[r]:
                break
            else:
                if r-l+1 > len(best):
                    best = s[l:r+1]
                l -= 1
                r += 1
        return best
            

        
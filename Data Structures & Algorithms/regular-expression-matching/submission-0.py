class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        memo = {}
        m, n = len(s), len(p)
        def dp(i,j):
            if j == n:
                return i == m
            if (i, j) in memo:
                return memo[(i,j)]
            matched = i < m and (p[j] == "." or p[j] == s[i])
            if j < n - 1 and p[j+1] == "*":
                res = dp(i, j + 2) or (matched and dp(i+1,j))
            else:
                res = matched and dp(i+1,j+1)
            memo[(i,j)] =res
            return memo[(i,j)]
                
        return dp(0,0)
        
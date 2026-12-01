class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # Make a matrix of all the combinations 
        # True for palindrome False for not 
        dp = [[False] * len(s) for _ in range (len(s))]
        for l in range (1,len(s)+1):
            for i in range (len(s)-l+1):
                j = i + l -1
                # Palindrome : Front = End and also inside is also palindrome
                dp[i][j] = (s[i] == s[j]) and ((i+1>j-1) or dp[i+1][j-1])
        res = []
        part = []
        def dfs(i):
            if i >= len(s):
                res.append(part[::])
                return 
            for j in range (i, len(s)):
                if dp[i][j]:
                    part.append(s[i:j+1])
                    dfs(j+1)
                    part.pop()
        
        dfs(0)
        return res
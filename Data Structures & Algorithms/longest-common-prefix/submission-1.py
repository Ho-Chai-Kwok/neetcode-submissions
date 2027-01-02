class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        a = strs[0]
        if not a:
            return ""
        for s in strs[1:]:
           
            i = 0
            if not s or a[0] != s[0]:
                return "" 
            while  i < len(a) and i < len(s) and a[i] == s[i]:
                i += 1
            a = a[:i]
        return a
        